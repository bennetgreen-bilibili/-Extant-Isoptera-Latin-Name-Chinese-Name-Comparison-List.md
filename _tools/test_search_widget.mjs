// Run with node _tools/test_search_widget.mjs from the repository root.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const source = readFileSync('assets/search-widget.js', 'utf8');
const flush = () => new Promise(resolve => setImmediate(resolve));
const hit = { results: [{ data: () => ({ url: '/old', meta: { title: 'Old' } }) }] };

function widget(load) {
  const nodes = {};
  const events = [];
  const window = { location: {}, goatcounter: { count: e => events.push(e) } };
  let pending;
  function element(id) {
    return nodes[id] ??= {
      innerHTML: '',
      value: '',
      addEventListener(type, callback) { this[type] = callback; },
      querySelector() {
        const href = this.innerHTML.match(/<a href="([^"]+)"/);
        return href && { getAttribute: () => href[1] };
      }
    };
  }
  const form = element('form');
  form.querySelector = () => element('home-input');
  vm.runInNewContext(source, {
    document: {
      currentScript: { getAttribute: key => key === 'data-text-error' ? 'Unavailable' : null },
      querySelector: key => key === '.home-query' ? form : null,
      getElementById: element, addEventListener() {},
      body: { classList: { remove() {} } }
    },
    window,
    Function: function () { return load; },
    setTimeout(callback) { pending = callback; },
    clearTimeout() { pending = null; }
  });
  const input = element('search-overlay-input');
  return {
    events,
    results: element('search-overlay-results'),
    all: element('search-overlay-all'),
    home(value) {
      element('home-input').value = value;
      let prevented = false;
      form.submit({ preventDefault() { prevented = true; } });
      assert.ok(prevented);
      return window.location.href;
    },
    type(value) { input.value = value; input.input(); },
    async tick() { const callback = pending; pending = null; callback?.(); await flush(); },
    close() { element('search-overlay-close').click(); },
    enter(isComposing = false) {
      input.keydown({ key: 'Enter', isComposing, preventDefault() {} });
      return window.location.href;
    }
  };
}

for (const action of ['clear', 'replace', 'close']) {
  let resolve;
  const w = widget(async () => ({ search: () => new Promise(done => { resolve = done; }) }));
  w.type('old');
  await w.tick();
  if (action === 'close') w.close();
  else w.type(action === 'clear' ? '' : 'new');
  resolve(hit);
  await flush();
  assert.doesNotMatch(w.results.innerHTML, /old/, action);
  if (action !== 'replace') assert.equal(w.results.innerHTML, '');
}

let calls = 0;
const w = widget(async () => ({ search() { calls++; return hit; } }));
w.type('old');
w.close();
await w.tick();
assert.equal(calls, 0);
const active = widget(async () => ({ search: async () => hit }));
active.type('old');
await active.tick();
assert.equal(active.enter(true), undefined);
assert.equal(active.enter(), '/old');
active.type('new');
assert.equal(active.enter(), '/search/#q=new');
assert.deepEqual(active.events, []);

const term = '乳白蚁 + a&b/#?';
const fragment = '/search/#q=' + encodeURIComponent(term);
assert.equal(active.home(' ' + term + ' '), fragment);
active.type(term);
assert.equal(active.all.href, fragment);
assert.equal(active.enter(), fragment);
active.type('');
assert.equal(active.all.href, '/search/');

for (const failure of ['import', 'init']) {
  const urls = [];
  const retry = widget(async url => {
    urls.push(url);
    if (urls.length === 1) {
      if (failure === 'import') throw Error('offline');
      return { init() { throw Error('offline'); }, search() {} };
    }
    return { search: async () => ({ results: [] }) };
  });
  retry.type('one');
  await retry.tick();
  assert.match(retry.results.innerHTML, /Unavailable/);
  retry.type('two');
  await retry.tick();
  assert.equal(urls.length, 2);
  assert.notEqual(urls[0], urls[1]);
  assert.match(retry.results.innerHTML, /No matching results/);
}
console.log('Search widget regression checks passed');
