// Homepage episode search — filters the real episode list (EPISODE_SEARCH_DATA,
// loaded from episode-search-data.js) by title, and links each result straight
// to its episode page (or the real YouTube video). Isolated in its own file per
// the site's established pattern of keeping features separate.
//
// Where the page carries each episode's clean title, guest and length (the v4
// home page: <script type="application/json" id="epRows">, written by
// tools/v4_titles.py from episode-meta.json), a result is a row: the still, the
// clean title, the guest and the length; the search finds a guest or a series
// as well as a title; and the last row opens the library on the same words
// (audit 22 Dec 2026, 3.8). The rows scroll in a list of their own and that
// last row stays in view under them; a phone shows a long title cut at a break
// (its fifth field). Without it, a result is the plain title as before.
(function () {
  const input = document.getElementById('epSearchInput');
  const btn = document.getElementById('epSearchBtn');
  const resultsBox = document.getElementById('epSearchResults');
  if (!input || !btn || !resultsBox || typeof EPISODE_SEARCH_DATA === 'undefined') return;

  let rows = null;
  try {
    const el = document.getElementById('epRows');
    if (el) rows = JSON.parse(el.textContent);
  } catch (e) { rows = null; }
  // the page's own link to the library says where the library and the episodes are from here (a translated page is a
  // folder deeper, and its links are relinked when it is built)
  const libLink = rows && (document.querySelector('#listen a.lib[href]') || document.querySelector('a[href$="library.html"]'));
  const libHref = libLink ? libLink.getAttribute('href') : '';
  const base = libHref ? libHref.replace(/library\.html.*$/, '') : '';

  function esc(s) {
    return String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  }
  function rowOf(ep) { return rows && ep.page ? rows[ep.page] : null; }
  function hrefOf(ep) {
    return ep.page ? base + 'episodes/' + ep.page + '.html' : 'https://www.youtube.com/watch?v=' + ep.video_id;
  }

  function runSearch() {
    const raw = input.value.trim();
    const query = raw.toLowerCase();
    if (!query) {
      resultsBox.classList.remove('active');
      resultsBox.innerHTML = '';
      return;
    }

    const narrow = !!(window.matchMedia && window.matchMedia('(max-width: 600px)').matches);
    const matches = EPISODE_SEARCH_DATA.filter((ep) => {
      if (ep.title.toLowerCase().includes(query)) return true;
      const r = rowOf(ep);
      return !!r && r.join(' ').toLowerCase().includes(query);
    }).slice(0, rows ? (narrow ? 5 : 6) : 8); // cap results so the dropdown stays manageable (five rows on a phone)

    const more = rows && libHref
      ? `<a class="esr-all" href="${esc(libHref.split('#')[0] + '#q=' + encodeURIComponent(raw))}">See all results in the Library <span aria-hidden="true">&rarr;</span></a>`
      : '';
    if (matches.length === 0) {
      resultsBox.innerHTML = '<div class="ep-search-empty">No episodes found matching that search.</div>' + more;
    } else if (!rows) {
      resultsBox.innerHTML = matches
        .map(
          (ep) =>
            `<a class="ep-search-result" href="${hrefOf(ep)}"${ep.page ? "" : ` target="_blank" rel="noopener"`}>${ep.title}</a>`
        )
        .join('');
    } else {
      resultsBox.innerHTML = '<div class="esr-list">' + matches
        .map((ep) => {
          const r = rowOf(ep);
          const title = r ? ((narrow && r[4]) || r[0]) : ep.title.split(' | ')[0];
          const sub = r ? [r[1], r[2]].filter(Boolean).join(' \u00b7 ') : '';
          const still = ep.video_id
            ? `<img class="esr-th" src="https://i.ytimg.com/vi/${esc(ep.video_id)}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async">`
            : '<span class="esr-th"></span>';
          return `<a class="ep-search-result esr" href="${esc(hrefOf(ep))}"${ep.page ? "" : ` target="_blank" rel="noopener"`}>${still}` +
            `<span class="esr-tx"><span class="esr-t">${esc(title)}</span>${sub ? `<span class="esr-s">${esc(sub)}</span>` : ''}</span></a>`;
        })
        .join('') + '</div>' + more;
    }
    resultsBox.classList.add('active');
    fade();
  }

  // the list fades at its foot while more rows wait below (a short screen), never over its last row
  function fade() {
    const list = resultsBox.querySelector('.esr-list');
    if (list) list.classList.toggle('is-more', list.scrollTop + list.clientHeight < list.scrollHeight - 2);
  }
  resultsBox.addEventListener('scroll', fade, true);

  input.addEventListener('input', runSearch);
  btn.addEventListener('click', runSearch);
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') runSearch();
  });

  // Close results when clicking outside
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.ep-search-section')) {
      resultsBox.classList.remove('active');
    }
  });
})();
