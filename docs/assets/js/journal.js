const root = document.documentElement
const theme = document.querySelector('#theme')
const system = matchMedia('(prefers-color-scheme: dark)')
function discussionTheme() {
  return theme.getAttribute('aria-pressed') === 'true' ? 'noborder_dark' : 'noborder_light'
}
function syncTheme() {
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : system.matches
  theme.setAttribute('aria-pressed', String(dark))
  const comments = document.querySelector('.giscus-frame')
  comments?.contentWindow.postMessage(
    { giscus: { setConfig: { theme: discussionTheme() } } },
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

// A collapsed discussion makes no third-party request. Keep the frame when
// closing so that reopening it retains the editor, replies and sign-in state.
const conversation = document.getElementById('conversation')
if (conversation) {
  const thread = conversation.querySelector('.giscus')
  const status = conversation.querySelector('[role="status"]')
  const client = document.createElement('script')
  function loadThread() {
    if (!conversation.open || client.isConnected) return
    status.textContent = 'Loading comments…'
    const slow = setTimeout(() => {
      status.textContent = 'Comments are taking a while. You can also visit GitHub below.'
    }, 10000)
    function finish(message) {
      clearTimeout(slow)
      status.textContent = message
    }
    client.onerror = () => finish('Comments could not load. Try reloading or visit GitHub below.')
    window.addEventListener('message', (event) => {
      const frame = thread.querySelector('iframe')
      if (event.origin !== 'https://giscus.app' || !frame || event.source !== frame.contentWindow) return
      if (event.data?.giscus?.resizeHeight) finish('')
    })
    Object.assign(client.dataset, thread.dataset, { theme: discussionTheme() })
    client.src = 'https://giscus.app/client.js'
    client.crossOrigin = 'anonymous'
    conversation.append(client)
  }
  function openLinkedThread() {
    const linked = /^#(giscus_thread|comments|discussioncomment-\d+)$/.test(location.hash)
    if (!linked && !new URLSearchParams(location.search).has('giscus')) return
    conversation.open = true
    conversation.scrollIntoView({ block: 'start' })
  }
  conversation.addEventListener('toggle', loadThread)
  window.addEventListener('hashchange', openLinkedThread)
  openLinkedThread()
}
