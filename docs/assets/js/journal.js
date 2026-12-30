const root = document.documentElement
const theme = document.querySelector('#theme')
const system = matchMedia('(prefers-color-scheme: dark)')
const conversation = document.getElementById('conversation')
function discussionTheme() {
  const dark = theme.getAttribute('aria-pressed') === 'true'
  const path = dark ? conversation.dataset.themeDark : conversation.dataset.themeLight
  // The HTTPS widget cannot load a theme from a local HTTP preview.
  if (!path || location.protocol !== 'https:') return dark ? 'noborder_dark' : 'noborder_light'
  return new URL(path, location.href).href
}
function syncTheme() {
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : system.matches
  theme.setAttribute('aria-pressed', String(dark))
  const comments = conversation?.querySelector('.giscus-frame')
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
const disclosure = menu.closest('details')
disclosure.addEventListener('toggle', () => {
  if (disclosure.open) disclosure.querySelector('a').focus()
})
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && disclosure.open) {
    disclosure.open = false
    menu.focus()
  }
})
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) disclosure.open = false
})
disclosure.addEventListener('focusout', event => {
  if (event.relatedTarget && !disclosure.contains(event.relatedTarget)) disclosure.open = false
})

// Only horizontal overflow needs a separate keyboard stop.
const scrollables = document.querySelectorAll('.prose table, .prose pre')
const observeOverflow = new ResizeObserver(entries => {
  for (const { target } of entries) {
    if (target.scrollWidth > target.clientWidth) target.tabIndex = 0
    else target.removeAttribute('tabindex')
  }
})
scrollables.forEach(element => observeOverflow.observe(element))

// A collapsed discussion makes no third-party request. Keep the frame when
// closing so that reopening it retains the editor, replies and sign-in state.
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
