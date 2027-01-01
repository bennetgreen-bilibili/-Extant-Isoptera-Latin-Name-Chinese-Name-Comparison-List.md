// Run with node _tools/test_list_search.mjs from the repository root.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const source = readFileSync('assets/search.js', 'utf8');
const flush = () => new Promise(resolve => setImmediate(resolve));
const index = [{ l: 'Mastotermes darwiniensis', z: '达尔文澳白蚁', r: '种', p: 'mastotermes-darwiniensis' }];
const labels = { 'data-search-page': '/es/search/', 'data-text-loading': 'Cargando', 'data-text-error': 'Error' };

function checklist() {
  const handlers = {}, timers = new Set(), requests = [], events = [];
  const input = { value: '', getAttribute: key => key === 'data-lang' ? 'es' : null,
    addEventListener(type, fn) { handlers[type] = fn; } };
  const results = { innerHTML: '', style: { display: 'none' } };
  vm.runInNewContext(source, {
    document: {
      currentScript: { getAttribute: key => labels[key] },
      getElementById: id => ({ 'search-input': input, 'search-results': results })[id],
      addEventListener: input.addEventListener
    },
    window: { goatcounter: { count(event) { events.push(event); } } },
    fetch(url) {
      assert.match(url, /\/search-index\.json$/);
      return new Promise((resolve, reject) => requests.push({ resolve, reject }));
    },
    setTimeout(fn) { timers.add(fn); return fn; },
    clearTimeout(fn) { timers.delete(fn); }
  });
  return {
    results, requests, handlers, events,
    type(value) { input.value = value; handlers.input(); },
    tick() { for (const fn of timers) { timers.delete(fn); fn(); } },
    async finish(rows = index) {
      const request = requests.at(-1);
      if (rows === 'offline') request.reject(Error('offline'));
      else request.resolve({ ok: rows !== 'http', json: async () => rows === 'http' ? index : rows });
      await flush();
    }
  };
}

const slow = checklist();
slow.type('old');
slow.tick();
assert.match(slow.results.innerHTML, /Cargando/);
slow.type('达尔文');
slow.tick();
assert.equal(slow.requests.length, 1);
await slow.finish();
assert.match(slow.results.innerHTML, /\/es\/species\/mastotermes-darwiniensis\//);
slow.type('A & B');
slow.tick();
assert.match(slow.results.innerHTML, /\/es\/search\/#q=A%20%26%20B/);
assert.deepEqual(slow.events, []);

for (const cancel of ['clear', 'escape', 'outside']) {
  const s = checklist();
  s.type('达尔文');
  s.tick();
  if (cancel === 'clear') s.type('');
  if (cancel === 'escape') s.handlers.keydown({ key: 'Escape' });
  if (cancel === 'outside') s.handlers.click({ target: { closest: () => null } });
  await s.finish();
  assert.equal(s.results.style.display, 'none', cancel);
}

for (const failure of ['offline', 'http', {}, [], [null]]) {
  const s = checklist();
  s.type('a&b');
  s.tick();
  await s.finish(failure);
  assert.match(s.results.innerHTML, /Error/);
  assert.match(s.results.innerHTML, /\/es\/search\/#q=a%26b/);
  s.handlers.focus();
  s.type('Mastotermes');
  s.tick();
  assert.equal(s.requests.length, 2);
  await s.finish();
  assert.match(s.results.innerHTML, /达尔文澳白蚁/);
  assert.deepEqual(s.events, []);
}
console.log('List search regression checks passed');
