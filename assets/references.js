(function () {
  'use strict';

  if (window.__refsPageInit) return;
  window.__refsPageInit = true;

  var COPIED_MS = 1800;

  function currentText(el) {
    if (!el) return '';
    return el.textContent.replace(/[\r\n]+$/, '');
  }

  function legacyCopy(text) {
    return new Promise(function (resolve, reject) {
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', 'readonly');
      area.style.position = 'fixed';
      area.style.top = '-1000px';
      area.style.left = '-1000px';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      area.setSelectionRange(0, area.value.length);
      var ok = false;
      try {
        ok = document.execCommand('copy');
      } catch (err) {
        ok = false;
      }
      document.body.removeChild(area);
      if (ok) resolve();
      else reject(new Error('copy-failed'));
    });
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () {
        return legacyCopy(text);
      });
    }
    return legacyCopy(text);
  }

  function flash(button) {
    var copied = button.getAttribute('data-refs-copied') || 'Copied';
    if (!button.getAttribute('data-refs-label')) {
      button.setAttribute('data-refs-label', button.textContent);
    }
    button.textContent = copied;
    button.classList.add('is-copied');
    window.clearTimeout(button._refsTimer);
    button._refsTimer = window.setTimeout(function () {
      button.textContent = button.getAttribute('data-refs-label');
      button.classList.remove('is-copied');
    }, COPIED_MS);
  }

  function onClick(event) {
    var button = event.target.closest ? event.target.closest('[data-refs-copy]') : null;
    if (!button) return;
    var selector = button.getAttribute('data-refs-copy');
    var source = selector ? document.querySelector(selector) : null;
    if (!source) return;
    event.preventDefault();
    copyText(currentText(source)).then(function () {
      flash(button);
    }).catch(function () {
    });
  }

  function setupExport() {
    var button = document.getElementById('refs-export-csl');
    if (!button || typeof window.fetch !== 'function' || typeof window.Blob !== 'function') return;
    button.hidden = false;
    button.addEventListener('click', function () {
      var url = button.getAttribute('data-refs-export');
      var filename = button.getAttribute('data-refs-filename') || 'references.csl.json';
      if (!url) return;
      button.disabled = true;
      window.fetch(url, { credentials: 'same-origin' }).then(function (response) {
        if (!response.ok) throw new Error('HTTP ' + response.status);
        return response.json();
      }).then(function (payload) {
        var items = ((payload && payload.references) || []).map(function (item) {
          return item.csl;
        }).filter(Boolean);
        var blob = new Blob([JSON.stringify(items, null, 2)], { type: 'application/json;charset=utf-8' });
        var href = URL.createObjectURL(blob);
        var link = document.createElement('a');
        link.href = href;
        link.download = filename;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        window.setTimeout(function () { URL.revokeObjectURL(href); }, 4000);
        flash(button);
      }).catch(function () {
      }).then(function () {
        button.disabled = false;
      });
    });
  }

  function ready(fn) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', fn);
    } else {
      fn();
    }
  }

  ready(function () {
    document.addEventListener('click', onClick);
    setupExport();
  });
})();
