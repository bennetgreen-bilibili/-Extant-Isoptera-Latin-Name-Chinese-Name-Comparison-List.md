(function () {
  var target = document.getElementById('pagefind-search');
  if (!target) return;

  var labels = document.currentScript.dataset;
  var base = (target.getAttribute('data-base') || '').replace(/\/$/, '');
  var bundle = base + '/pagefind/';
  var fallback;

  function showFallback() {
    if (fallback) return;
    fallback = document.createElement('p');
    fallback.className = 'search-fallback';
    fallback.setAttribute('role', 'status');
    fallback.textContent = labels.error + ' ';
    var link = document.createElement('a');
    link.href = labels.listUrl;
    link.textContent = labels.listLabel;
    fallback.appendChild(link);
    target.insertAdjacentElement('afterend', fallback);
  }

  function clearFallback() {
    if (fallback) fallback.remove();
    fallback = null;
  }

  var relBase = base ? base.replace(/^https?:\/\/[^/]+/, '') : '';
  function fixUrl(url) {
    if (!url || !base) return url;
    if (relBase && (url === relBase || url.indexOf(relBase + '/') === 0)) return url;
    if (url.indexOf(base + '/') === 0) return url;
    if (url.charAt(0) === '/') return base + url;
    return base + '/' + url;
  }

  function processResult(result) {
    if (!result) return result;
    result.url = fixUrl(result.url);
    if (result.sub_results && result.sub_results.length) {
      for (var i = 0; i < result.sub_results.length; i++) {
        result.sub_results[i].url = fixUrl(result.sub_results[i].url);
      }
    }
    return result;
  }

  function readQuery() {
    var url = new URL(window.location.href);
    var q = new URLSearchParams(url.hash.slice(1)).get('q');
    // Old bookmarks may already have sent ?q= to the host. Strip it from
    // subsequent navigations without losing unrelated parameters.
    if (url.searchParams.has('q')) {
      if (q === null) q = url.searchParams.get('q');
      url.searchParams.delete('q');
      url.hash = q ? 'q=' + encodeURIComponent(q) : '';
      try { window.history.replaceState(window.history.state, '', url.href); } catch (e) {}
    }
    return q;
  }

  function init() {
    var query = readQuery();
    if (typeof PagefindUI === 'undefined') { showFallback(); return; }
    var ui;
    try {
      ui = new PagefindUI({
        element: '#pagefind-search',
        noWorker: true,
        bundlePath: bundle,
        baseUrl: base + '/',
        showSubResults: true,
        showImages: false,
        autofocus: true,
        processResult: processResult,
        translations: {
          placeholder: labels.placeholder,
          zero_results: labels.empty,
          load_more: labels.more,
          clear_search: labels.clear,
          search_label: labels.label
        }
      });
    } catch (err) {
      showFallback();
      return;
    }

    var timer;
    function run(q) {
      clearTimeout(timer);
      clearFallback();
      try {
        ui.triggerSearch(q);
      } catch (err) {
        showFallback();
        return;
      }
      if (!q) return;
      timer = setTimeout(function () {
        // Zero results is a valid response. Keep the input usable even if
        // the index is taking unusually long to load.
        if (target.querySelector('.pagefind-ui__result')) return;
        var note = target.querySelector('.pagefind-ui__message');
        if (!note || !note.textContent.trim()) showFallback();
      }, 8000);
    }

    target.addEventListener('input', function (ev) {
      clearTimeout(timer);
      clearFallback();
      if (query !== null && ev.target.value !== query) {
        // An edited or cleared search must not keep sharing the old term.
        query = null;
        try {
          window.history.replaceState(window.history.state, '', window.location.href.split('#')[0]);
        } catch (e) {}
      }
    });
    window.addEventListener('hashchange', function () {
      var next = readQuery();
      if (next === null && query === null) return;
      query = next;
      run(query || '');
    });
    if (query) run(query);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
