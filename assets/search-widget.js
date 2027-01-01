(function () {
  var overlay = document.getElementById('search-overlay');
  if (!overlay) return;

  var script = document.currentScript;
  var attr = function (name, fallback) {
    var v = script && script.getAttribute(name);
    return v ? v : fallback;
  };
  var BASE = attr('data-base', '');
  var BUNDLE = attr('data-bundle', BASE + '/pagefind/');
  var SEARCH_PAGE = attr('data-search-page', BASE + '/search/');
  var T = {
    empty: attr('data-text-empty', 'No matching results'),
    error: attr('data-text-error', 'Search unavailable. Please try again.'),
    loading: attr('data-text-loading', 'Searching…')
  };

  var input = document.getElementById('search-overlay-input');
  var resultsEl = document.getElementById('search-overlay-results');
  var allLink = document.getElementById('search-overlay-all');
  var closeBtn = document.getElementById('search-overlay-close');
  var backdrop = document.getElementById('search-overlay-backdrop');
  var trigger = document.getElementById('nav-search-btn');
  if (!input || !resultsEl) return;

  var dynamicImport = null;
  try {
    dynamicImport = new Function('p', 'return import(p);');
  } catch (e) {
    dynamicImport = null;
  }

  var pagefindPromise = null;
  var retries = 0;
  var renderedQuery = '';
  var timer = null;
  var requestSeq = 0;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  var REL_BASE = BASE ? BASE.replace(/^https?:\/\/[^/]+/, '') : '';
  function fixUrl(url) {
    if (!url) return SEARCH_PAGE;
    if (!BASE) return url;
    if (REL_BASE && (url === REL_BASE || url.indexOf(REL_BASE + '/') === 0)) return url;
    if (url.indexOf(BASE + '/') === 0) return url;
    return url.charAt(0) === '/' ? BASE + url : BASE + '/' + url;
  }

  function loadPagefind() {
    if (!dynamicImport) return Promise.resolve(null);
    if (!pagefindPromise) {
      // Browsers may cache a failed module import for the same URL.
      var url = BUNDLE + 'pagefind.js' + (retries ? '?retry=' + retries : '');
      pagefindPromise = dynamicImport(url).then(function (pf) {
        if (!pf || typeof pf.search !== 'function') throw new Error('Invalid Pagefind module');
        if (pf.options && BASE) return Promise.resolve(pf.options({
          basePath: BUNDLE, baseUrl: BASE + '/'
        })).then(function () { return pf; });
        return pf;
      }).then(function (pf) {
        return Promise.resolve(pf.init && pf.init()).then(function () { return pf; });
      }).catch(function () {
        retries++;
        pagefindPromise = null;
        return null;
      });
    }
    return pagefindPromise;
  }

  function showState(text) {
    resultsEl.innerHTML = '<li class="so-state">' + esc(text) + '</li>';
  }

  // Keep terms out of HTTP requests, including the native form fallback
  // (the home input intentionally has no name).
  function searchUrl(term) {
    return SEARCH_PAGE + (term ? '#q=' + encodeURIComponent(term) : '');
  }

  var homeForm = document.querySelector('.home-query');
  if (homeForm) {
    homeForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var term = homeForm.querySelector('input').value.trim();
      if (term) window.location.href = searchUrl(term);
    });
  }

  function render(items) {
    if (!items.length) {
      showState(T.empty);
      return;
    }
    var html = '';
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      var title = (it.meta && it.meta.title) || it.url || '';
      var excerpt = it.excerpt || it.plain_excerpt || '';
      html += '<li><a href="' + esc(fixUrl(it.url)) + '">'
        + '<span class="so-title">' + esc(title) + '</span>'
        + '<span class="so-excerpt">' + excerpt + '</span></a></li>';
    }
    resultsEl.innerHTML = html;
  }

  function cancelSearch() {
    clearTimeout(timer);
    requestSeq++;
    renderedQuery = '';
    resultsEl.innerHTML = '';
  }

  function updateSearch(immediate) {
    cancelSearch();
    var q = input.value.trim();
    if (allLink) allLink.href = searchUrl(q);
    if (!q) return;
    var seq = requestSeq;
    showState(T.loading);
    if (immediate) run(q, seq);
    else timer = setTimeout(function () { run(q, seq); }, 180);
  }

  function run(q, seq) {
    loadPagefind().then(function (pf) {
      if (seq !== requestSeq) return;
      if (!pf) {
        showState(T.error);
        return;
      }
      return pf.search(q).then(function (res) {
        if (seq !== requestSeq) return;
        var slice = (res.results || []).slice(0, 8);
        return Promise.all(slice.map(function (r) { return r.data(); })).then(function (items) {
          if (seq !== requestSeq) return;
          render(items);
          renderedQuery = q;
        });
      });
    }).catch(function () {
      if (seq === requestSeq) showState(T.error);
    });
  }

  var lastFocused = null;

  function open() {
    if (!overlay.hidden) return;
    lastFocused = document.activeElement;
    overlay.hidden = false;
    document.body.classList.add('search-overlay-open');
    input.focus();
    updateSearch(true);
  }

  function close() {
    if (overlay.hidden) return;
    cancelSearch();
    overlay.hidden = true;
    document.body.classList.remove('search-overlay-open');
    if (lastFocused && lastFocused.focus) lastFocused.focus();
  }

  function toggle() {
    if (overlay.hidden) open();
    else close();
  }

  input.addEventListener('input', function () {
    updateSearch(false);
  });

  input.addEventListener('keydown', function (ev) {
    if (ev.isComposing || ev.keyCode === 229) return;
    if (ev.key === 'Enter') {
      var first = renderedQuery && renderedQuery === input.value.trim() && resultsEl.querySelector('a');
      if (first) {
        ev.preventDefault();
        window.location.href = first.getAttribute('href');
      } else if (input.value.trim()) {
        ev.preventDefault();
        close();
        window.location.href = searchUrl(input.value.trim());
      }
    } else if (ev.key === 'ArrowDown') {
      var link = resultsEl.querySelector('a');
      if (link) {
        ev.preventDefault();
        link.focus();
      }
    }
  });

  resultsEl.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') close();
  });

  document.addEventListener('keydown', function (ev) {
    var key = ev.key || '';
    if ((ev.ctrlKey || ev.metaKey) && (key === 'k' || key === 'K')) {
      ev.preventDefault();
      toggle();
      return;
    }
    if (key === 'Escape' && !overlay.hidden) {
      close();
      return;
    }
    if (key === '/' && overlay.hidden) {
      var t = ev.target;
      var tag = t && t.tagName ? t.tagName.toLowerCase() : '';
      if (tag !== 'input' && tag !== 'textarea' && tag !== 'select' && !(t && t.isContentEditable)) {
        ev.preventDefault();
        open();
      }
    }
  });

  if (trigger) trigger.addEventListener('click', toggle);
  if (allLink) allLink.addEventListener('click', function (ev) {
    // From the search page this can be a same-document fragment change.
    if (!ev.ctrlKey && !ev.metaKey && !ev.shiftKey && !ev.altKey) close();
  });
  if (closeBtn) closeBtn.addEventListener('click', close);
  if (backdrop) backdrop.addEventListener('click', close);
})();
