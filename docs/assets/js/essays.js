const filters = document.querySelector('.filters')
const topics = filters.querySelector('select')
const categories = filters.querySelectorAll('[data-filter]')
const essays = document.querySelectorAll('[data-topics]')
const summary = document.querySelector('.filter-summary')

function applyFilter() {
  const key = new URLSearchParams(location.search).get('topic') || ''
  const category = [...categories].find(link => link.dataset.filter === key)
  topics.value = [...topics.options].some(option => option.value === key) ? key : ''
  const active = category ? category.dataset.filter : topics.value
  for (const link of categories) {
    if (link.dataset.filter === active) link.setAttribute('aria-current', 'true')
    else link.removeAttribute('aria-current')
  }
  let count = 0
  for (const essay of essays) {
    essay.hidden = Boolean(active && !essay.dataset.topics.split(' ').includes(active))
    if (!essay.hidden) count++
  }
  summary.hidden = !active
  summary.textContent = count + (count === 1 ? ' essay' : ' essays')
}

function filterBy(key) {
  const url = new URL(location.href)
  if (key) url.searchParams.set('topic', key)
  else url.searchParams.delete('topic')
  if (location.href !== url.href) history.pushState(null, '', url)
  applyFilter()
}

for (const link of categories) {
  link.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
    event.preventDefault()
    filterBy(link.dataset.filter)
  })
}
topics.addEventListener('change', () => filterBy(topics.value))
window.addEventListener('popstate', applyFilter)
window.addEventListener('pageshow', applyFilter)
filters.hidden = false
applyFilter()
