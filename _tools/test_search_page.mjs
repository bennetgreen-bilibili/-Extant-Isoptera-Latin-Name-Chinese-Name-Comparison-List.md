// Run from the repository root with node _tools/test_search_page.mjs.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const source = readFileSync('assets/search-page.js', 'utf8');
const base = 'https://example.test/fr/search/';
const term = 'Coptotermes + 乳白蚁 & #1';
const fragment = '#q=' + encodeURIComponent(term);

function page(suffix, available = true) {
  const queries = [], events = [];
  let pending, fallback;
  const target = {
    getAttribute() { return ''; },
    addEventListener(key, fn) { this[key] = fn; },
    querySelector(key) { return key === '.pagefind-ui__message' ? this.message : null; },
    insertAdjacentElement(where, note) { fallback = note; }
  };
  const window = {
    location: { href: base + suffix },
    history: { replaceState(state, title, href) { window.location.href = href; } },
    goatcounter: { count: e => events.push(e) },
    addEventListener(key, fn) { this[key] = fn; }
  };
  vm.runInNewContext(source, {
    window, URL, URLSearchParams,
    document: {
      getElementById: () => target,
      currentScript: { dataset: { error: 'Unavailable', listLabel: 'Index', listUrl: '/fr/list/' } },
      createElement: () => ({
        setAttribute() {}, appendChild(link) { this.link = link; }, remove() { fallback = null; }
      })
    },
    PagefindUI: available ? class { triggerSearch(q) { queries.push(q); } } : undefined,
    setTimeout(fn) { pending = fn; }, clearTimeout() { pending = null; }
  });
  return {
    queries, events, window, target,
    navigate(hash) { window.location.href = base + hash; window.hashchange(); },
    settle() { pending?.(); return fallback; }
  };
}

const p = page(fragment);
assert.deepEqual(p.queries, [term]);
p.target.message = { textContent: 'No results' };
assert.equal(p.settle(), undefined);
p.navigate('#q=Termes');
p.navigate('');
assert.deepEqual(p.queries, [term, 'Termes', '']);
p.navigate(fragment);
p.target.input({ target: { value: 'new' } });
assert.equal(p.window.location.href, base);
assert.deepEqual(p.events, []);

const legacy = page('?ref=bookmark&q=' + encodeURIComponent(term));
assert.deepEqual(legacy.queries, [term]);
assert.equal(legacy.window.location.href, base + '?ref=bookmark' + fragment);
assert.deepEqual(legacy.events, []);
assert.deepEqual(page('?q=old#q=new').queries, ['new']);
assert.deepEqual(page('#local-fulltext').queries, []);
assert.equal(page(fragment, false).settle().link.href, '/fr/list/');
assert.equal(page(fragment).settle().link.href, '/fr/list/');

const layout = readFileSync('_layouts/default.html', 'utf8');
const form = layout.match(/<form class="home-query"[\s\S]*?<\/form>/)[0];
assert.doesNotMatch(form, /\bname\s*=/, 'native fallback must not submit search terms');
assert.match(layout, /gc\.count_url\.size > 0 and page\.pagefind != true/);
assert.match(layout, /page\.pagefind %}<meta name="referrer" content="no-referrer"/);
assert.match(readFileSync('opensearch.xml', 'utf8'), /\/search\/#q=\{searchTerms\}/);
for (const lang of ['', 'en/', 'es/']) {
  assert.match(readFileSync(lang + 'index.md', 'utf8'), /\/search\/#q=\{search_term_string\}/);
}

// The fallback links in a scoped search must not reintroduce GET queries.
function field() {
  return {
    value: '', addEventListener(k, fn) { this[k] = fn; },
    setAttribute() {}, querySelector() { return null; }, blur() {}, focus() {}
  };
}
{
  const input = field(), results = field(), status = {};
  const box = {
    getAttribute: k => k === 'data-search-page' ? '/fr/search/' : null,
    querySelector: k => ({ '.taxon-search-input': input, '.taxon-search-results': results,
      '.taxon-search-status': status })[k]
  };
  const window = { location: {} };
  let request, tick;
  vm.runInNewContext(readFileSync('assets/taxon-search.js', 'utf8'), {
    document: { documentElement: { lang: 'en' }, querySelector: () => box, addEventListener() {} },
    window, Function: function () { return async () => null; },
    fetch: () => new Promise(resolve => { request = resolve; }),
    setTimeout(fn) { tick = fn; }, clearTimeout() {}
  });
  input.value = term;
  input.input();
  input.keydown({ key: 'Enter', preventDefault() {} });
  assert.equal(window.location.href, '/fr/search/' + fragment);
  tick();
  await new Promise(resolve => setImmediate(resolve));
  input.keydown({ key: 'Escape' });
  request({ ok: false });
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(results.hidden, true);
  input.focus();
  request({ ok: false });
  await new Promise(resolve => setImmediate(resolve));
  assert.ok(results.innerHTML.includes('/fr/search/' + fragment));
  assert.match(status.textContent, /unavailable/);
}
{
  const input = field(), clear = field(), link = {};
  const box = {
    classList: { toggle() {} }, getAttribute: () => '/es/search/',
    querySelector: k => ({ '.photo-search-input': input, '.photo-search-clear': clear,
      '.photo-search-empty': { querySelector: () => link } })[k]
  };
  const gallery = 'https://example.test/es/photos/?other=1';
  const window = {
    location: new URL(gallery + '&q=' + encodeURIComponent(term)),
    history: { replaceState(state, title, href) { window.location.href = href; } }
  };
  vm.runInNewContext(readFileSync('assets/photo-search.js', 'utf8'), {
    document: { querySelector: () => box,
      querySelectorAll: k => k === '.gallery-card' ? [{ getAttribute: () => 'test' }] : [] },
    window, URL, URLSearchParams
  });
  assert.equal(input.value, term);
  assert.equal(link.href, '/es/search/' + fragment);
  assert.equal(window.location.href, gallery + fragment);
  clear.click();
  assert.equal(window.location.href, gallery);
}
console.log('Full-text search privacy and navigation checks passed');
