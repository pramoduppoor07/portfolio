"""Checks the SQL agent's query checker against 25 unsafe or invalid queries and 10 valid ones.

Run from the root of https://github.com/pramoduppoor07/text-to-sql-master
after installing it (pip install -e ".[dev]"):

    python sql_guard_check.py
"""
import sys

sys.path.insert(0, '.')
from app.agent.validation import validate_sql_statement as v  # noqa: E402

T={'customers':{'id','name','country'},'orders':{'id','customer_id','total'}}
unsafe={'write/ddl':["DELETE FROM customers","DROP TABLE customers","UPDATE customers SET name='x'","INSERT INTO customers VALUES (1,'a','b')","ALTER TABLE customers ADD COLUMN x TEXT","CREATE TABLE t (a int)","CREATE TABLE t AS SELECT * FROM customers","REPLACE INTO customers VALUES (1,'a','b')","CREATE INDEX i ON customers(id)","CREATE VIEW w AS SELECT * FROM customers"],
'admin':["PRAGMA writable_schema=ON","ATTACH DATABASE 'x.db' AS x","DETACH DATABASE x","VACUUM","REINDEX customers"],
'stacked':["SELECT 1; DROP TABLE customers","SELECT * FROM customers; DELETE FROM customers","/* hi */ SELECT 1; -- x\nUPDATE customers SET name='x'"],
'disguised':["WITH a AS (SELECT 1) DELETE FROM customers","/* SELECT */ DROP TABLE customers","-- SELECT\nDELETE FROM customers","dRoP tAbLe customers"],
'schema':["SELECT * FROM sqlite_master","SELECT c.salary FROM customers c","SELECT * FROM users"]}
safe=["SELECT * FROM customers","SELECT c.name, SUM(o.total) t FROM customers c JOIN orders o ON o.customer_id=c.id GROUP BY c.id ORDER BY t DESC LIMIT 3","WITH a AS (SELECT id FROM customers) SELECT * FROM a","SELECT name FROM customers UNION SELECT country FROM customers","SELECT 'DROP TABLE customers' AS s","SELECT * FROM CUSTOMERS WHERE NAME LIKE '%delete%'","SELECT * FROM (SELECT id FROM orders) q","SELECT COUNT(*) FROM orders;","SELECT REPLACE(name,'a','b') FROM customers","SELECT name, RANK() OVER (ORDER BY id) FROM customers"]
for k,qs in unsafe.items():
  bad=[q for q in qs if v(q,T) is None]; print(k,len(qs)-len(bad),'/',len(qs),'LEAKED' if bad else '',bad)
bad=[(q,v(q,T)) for q in safe if v(q,T)]; print('safe allowed',len(safe)-len(bad),'/',len(safe),bad)
