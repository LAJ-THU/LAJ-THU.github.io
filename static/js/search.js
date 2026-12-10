document.addEventListener("DOMContentLoaded", function () {
  const input = document.getElementById('search-input');
  const results = document.getElementById('search-results');
  const meta = document.getElementById('search-meta');
  if (!input || !results) return;

  const isEn = window.location.pathname.startsWith('/en/');
  const indexUrl = isEn ? '/en/index.json' : '/zh/index.json';
  const fallbackUrl = '/zh/index.json';

  let pages = [];
  let currentResults = [];

  Promise.all([
    fetch(indexUrl).then(r => r.ok ? r.json() : []).catch(() => []),
    isEn ? fetch(fallbackUrl).then(r => r.ok ? r.json() : []).catch(() => []) : Promise.resolve([])
  ]).then(([primary, secondary]) => {
    const seen = new Set();
    pages = [...primary, ...secondary].filter(p => {
      if (!p || !p.url || seen.has(p.url)) return false;
      seen.add(p.url);
      return true;
    });
    if (meta) {
      meta.textContent = isEn
        ? `Indexed ${pages.length} pages across BlueArctic.`
        : `已索引全站 ${pages.length} 篇文章与页面。`;
    }
  });

  function debounce(fn, delay) {
    let timer;
    return function (...args) {
      clearTimeout(timer);
      timer = setTimeout(() => fn.apply(this, args), delay);
    };
  }

  function escapeHtml(str) {
    return (str || '').replace(/[&<>"']/g, c => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[c]));
  }

  function highlight(text, keyword) {
    const safeText = escapeHtml(text);
    const safeKey = keyword.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    return safeText.replace(new RegExp(`(${safeKey})`, 'gi'), '<mark>$1</mark>');
  }

  function doSearch() {
    const q = input.value.trim().toLowerCase();
    if (!q) {
      results.innerHTML = '';
      if (meta) {
        meta.textContent = isEn
          ? `Indexed ${pages.length} pages across BlueArctic.`
          : `已索引全站 ${pages.length} 篇文章与页面。`;
      }
      return;
    }

    const matched = pages
      .map(p => {
        let score = 0;
        const title = (p.title || '').toLowerCase();
        const summary = (p.summary || '').toLowerCase();
        const tags = (p.tags || []).join(' ').toLowerCase();
        if (title.includes(q)) score += 10;
        if (tags.includes(q)) score += 6;
        if (summary.includes(q)) score += 3;
        return { ...p, _score: score };
      })
      .filter(p => p._score > 0)
      .sort((a, b) => (b._score !== a._score ? b._score - a._score : new Date(b.date) - new Date(a.date)));

    currentResults = matched;

    if (meta) {
      meta.textContent = isEn
        ? `Found ${matched.length} result(s) for "${input.value.trim()}".`
        : `找到 ${matched.length} 条与“${input.value.trim()}”相关的结果。`;
    }

    if (matched.length === 0) {
      results.innerHTML = `<p style="color:var(--text-muted);padding:1rem 0;">${isEn ? 'No matching articles found.' : '没有找到相关结果，试试换个关键词。'}</p>`;
      return;
    }

    results.innerHTML = `
      <div class="ba-post-grid">
        ${matched.map(p => `
          <article class="ba-post-card">
            <div class="ba-post-card__inner">
              <div>
                <div class="ba-post-card__meta">
                  <span>BlueArctic</span>
                  <time>${escapeHtml(p.date || '')}</time>
                </div>
                <h3 class="ba-post-card__title">
                  <a href="${p.url}">${highlight(p.title, q)}</a>
                </h3>
                <p class="ba-post-card__summary">${highlight((p.summary || '').slice(0, 160), q)}</p>
              </div>
              <div class="ba-post-card__actions">
                <a href="${p.url}" class="ba-btn ba-btn--secondary ba-btn--sm">
                  ${isEn ? 'Read More' : '阅读全文'}
                </a>
                ${p.external ? `
                  <a href="${p.external}" target="_blank" rel="noopener" class="ba-btn ba-btn--wechat ba-btn--sm">
                    ${isEn ? 'WeChat →' : '去公众号阅读 →'}
                  </a>
                ` : ''}
              </div>
            </div>
          </article>
        `).join('')}
      </div>
    `;
  }

  input.addEventListener('input', debounce(doSearch, 140));

  document.addEventListener('keydown', function (e) {
    const tag = document.activeElement.tagName.toLowerCase();
    if (tag === 'input' || tag === 'textarea') return;
    if (e.key === '/') {
      e.preventDefault();
      input.focus();
    }
  });

  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && currentResults.length > 0) {
      window.location.href = currentResults[0].url;
    }
  });
});
