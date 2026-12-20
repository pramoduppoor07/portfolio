// Code generator diagram: plays through once when seen, then follows clicks.
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
const loop = document.getElementById('loop')
const steps = [...document.getElementById('steps').children]
let timer
function show(b) {
  steps.forEach(s => s.setAttribute('aria-pressed', s === b))
  const on = b.dataset.on.split(' ')
  loop.querySelectorAll('[data-k]').forEach(n => n.classList.toggle('on', on.includes(n.dataset.k)))
}
const watcher = new IntersectionObserver(seen => {
  if (!seen.some(s => s.isIntersecting)) return
  watcher.disconnect()
  let i = 0
  timer = setInterval(() => { show(steps[++i]); if (i === steps.length - 1) clearInterval(timer) }, 1800)
}, { threshold: .6 })
steps.forEach(b => b.onclick = () => { watcher.disconnect(); clearInterval(timer); show(b) })
show(steps[0])
if (!calm) watcher.observe(loop)
