const root = document.documentElement
const theme = document.querySelector('#theme')
const system = matchMedia('(prefers-color-scheme: dark)')
function syncTheme() {
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : system.matches
  theme.setAttribute('aria-pressed', String(dark))
  const comments = document.querySelector('.giscus-frame')
  comments?.contentWindow.postMessage(
    { giscus: { setConfig: { theme: dark ? 'dark' : 'light' } } },
    'https://giscus.app',
  )
}
theme.hidden = false
theme.addEventListener('click', () => {
  root.dataset.theme = theme.getAttribute('aria-pressed') === 'true' ? 'light' : 'dark'
  try {
    localStorage.setItem('preangel-theme', root.dataset.theme)
  } catch {}
  syncTheme()
})
syncTheme()
system.addEventListener('change', syncTheme)
document.addEventListener(
  'load',
  (event) => {
    if (event.target.matches?.('.giscus-frame')) syncTheme()
  },
  true,
)

const menu = document.querySelector('#menu')
const mobile = matchMedia('(max-width: 800px)')
const nav = document.querySelector('#navigation')
function setMenu(open) {
  menu.hidden = !mobile.matches
  menu.setAttribute('aria-expanded', String(open))
  nav.hidden = mobile.matches && !open
}
setMenu(false)
mobile.addEventListener('change', () => setMenu(false))
menu.addEventListener('click', () => {
  setMenu(nav.hidden)
  if (!nav.hidden) nav.querySelector('a').focus()
})
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && mobile.matches && !nav.hidden) {
    setMenu(false)
    menu.focus()
  }
})
document.addEventListener('click', (e) => {
  if (!menu.contains(e.target)) setMenu(false)
})
