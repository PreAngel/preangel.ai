async function initSearch() {
  const input = document.getElementById('q')
  const results = document.getElementById('results')
  const status = document.getElementById('result-count')
  try {
    const response = await fetch(input.dataset.index)
    if (!response.ok) throw new Error('No search index')
    const { docs } = await response.json()
    function search() {
      const term = input.value.trim().toLowerCase()
      const terms = term.split(/\s+/)
      const matches = term
        ? docs.filter((doc) => {
            const text = [doc.title, doc.excerpt, doc.tags, doc.categories, doc.keywords]
              .join(' ')
              .toLowerCase()
            return terms.every((word) => text.includes(word))
          })
        : []
      results.replaceChildren()
      status.textContent = term
        ? matches.length + (matches.length === 1 ? ' result' : ' results')
        : ''
      for (const doc of matches) {
        const link = document.createElement('a')
        link.href = doc.url
        link.className = 'result'
        link.textContent = doc.title
        const excerpt = document.createElement('p')
        excerpt.textContent = doc.excerpt
        link.append(excerpt)
        results.append(link)
      }
    }
    input.addEventListener('input', search)
    search()
  } catch {
    status.textContent = 'Search is unavailable. Please reload the page or browse Essays.'
  }
}
initSearch()
