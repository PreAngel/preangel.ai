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
      const terms = term.split(/[\s&-]+/).filter(Boolean)
      const matches = terms.length
        ? docs.filter((doc) => {
            const text = [doc.title, doc.excerpt, doc.tags, doc.categories, doc.keywords]
              .join(' ')
              .toLowerCase()
              .replaceAll('-', ' ')
            return terms.every((word) => text.includes(word))
          })
        : []
      // Prioritize exact titles. Keep the original order for equally close hits.
      function rank(doc) {
        if (doc.title.toLowerCase() === term) return doc.kind === 'Book' ? 0 : 1
        return doc.title.toLowerCase().includes(term) ? 2 : 3
      }
      matches.sort((a, b) => rank(a) - rank(b))
      results.replaceChildren()
      status.textContent = term
        ? matches.length + (matches.length === 1 ? ' result' : ' results')
        : ''
      if (term && !matches.length) {
        const browse = document.createElement('a')
        browse.href = input.dataset.archive
        browse.className = 'under'
        browse.textContent = 'Try a shorter phrase or browse all essays →'
        results.append(browse)
      }
      for (const doc of matches) {
        const link = document.createElement('a')
        link.href = doc.url
        link.className = 'result'
        const label = document.createElement('span')
        label.className = 'kicker'
        label.textContent = doc.kind
        const target = new URL(doc.url, location.href)
        if (target.origin !== location.origin) label.textContent += ' · ' + target.hostname
        link.append(label, doc.title)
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
