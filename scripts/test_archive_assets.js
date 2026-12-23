const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const calls = [];
const context = {URL, Request, document: {baseURI:'https://dboka.github.io/Izstrade_kutsmesli/'}, window: {
  KIRI_ARCHIVE_ASSETS: {base_url:'https://raw.githubusercontent.com/dboka/Izstrade_kutsmesli/main/',
    paths:['data/thermal/history/v4/20261101/metrics.bin.gz']},
  fetch: (input, options) => {calls.push([input, options]);return Promise.resolve({ok:true});},
}};
vm.runInNewContext(fs.readFileSync('src/archive-assets.js', 'utf8'), context);
context.window.fetch('data/thermal/history/v4/20261101/metrics.bin.gz?v=4');
assert.equal(calls[0][0], 'https://raw.githubusercontent.com/dboka/Izstrade_kutsmesli/main/data/thermal/history/v4/20261101/metrics.bin.gz?v=4');
context.window.fetch('data/thermal/latest.json');
assert.equal(calls[1][0], 'data/thermal/latest.json');
context.window.fetch('https://other.example/data/thermal/history/v4/20261101/metrics.bin.gz');
assert.equal(calls[2][0], 'https://other.example/data/thermal/history/v4/20261101/metrics.bin.gz');
context.window.fetch('data/thermal/history/v4/20261101/metrics.bin.gz', {method:'POST'});
assert.equal(calls[3][0], 'data/thermal/history/v4/20261101/metrics.bin.gz');
console.log('Historical asset routing preserves current data, external requests and request methods');
