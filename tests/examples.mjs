// Run only against the trusted examples from this checkout.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const script = file => fs.readFileSync(file, 'utf8').split('<script>')[1].split('</script>')[0];
// Replay every path from the published prototype. Check the rule that links C2 and C3.
const bookingMock = script('docs/index.html').split('function find()')[0];
vm.runInNewContext(bookingMock + `
assert.deepEqual(Object.keys(PATHS).sort().join(','), 'A1,A2,B1,B2,C1,C2,C3,D1,D2');
for (variant of ['1','2']) for (path of Object.keys(PATHS)) {
  begin(0);
  assert.equal(trail.length, steps().length + 1);
  for (let i = 0; i < trail.length; i++) {
    go(i);
    assert(page().length > 0);
    const action = steps()[i-1]?.[1];
    if (action === 'give:daniel') assert(canUndo(booking('daniel')));
    if (action === 'undo:daniel') {
      const guest = booking('daniel');
      assert.equal(guest.status,'booked');
      assert.equal(guest.spot,'9');
      assert.equal(guest.people,4);
      assert.equal(hm(guest.start),'20:00');
      assert.equal(app.now - guest.start,15);
    }
    if (path === 'C2' && action === 'seat:priya') {
      assert(!canUndo(booking('daniel')));
      assert.equal(booking('priya').spot,'9');
      act('undo:daniel');
      assert.equal(booking('daniel').status,'given');
    }
  }
  if (['C2','C3'].includes(path)) {
    assert.equal(booking('daniel').status,'seated');
    assert.equal(booking('daniel').spot, path === 'C2' ? '10' : '9');
  }
}
`, {assert,URLSearchParams,location:{search:''},document:{documentElement:{dataset:{}}},queueMicrotask(){}});
console.log('Nine booking paths passed in each layout, including both outcomes for table 9.');
const checkout = script('examples/mock/example.html').split('function find()')[0];
vm.runInNewContext(checkout+`
let runs=0;
for (variant of ['1','2']) for (path of ['A1','A2','B1','B2','C1','C2']) {
  begin(0);
  assert.equal(app.screen.sam,'cart');
  for(let n=0;n<steps().length;n++){
    const action=steps()[n][1];
    if(action==='pay') assert(app.filled && app.card && !app.paying);
    go(n+1);
    if(action==='declined') assert(app.filled && app.refused==='4821' && !app.card);
    if(action==='slow') assert.equal(app.screen.sam,'checking');
    if(action==='soldout') assert.equal(app.many.towels,0);
  }
  assert.equal(app.screen.sam,'done');
  assert(!app.paying);
  if(path==='B1') assert.equal(app.card,'7306');
  if(path==='C2') assert.equal(app.many.mug,1);
  runs++;
}
assert.equal(runs,12);
`,{assert,URLSearchParams,location:{search:''},document:{documentElement:{dataset:{}}}});
console.log('Checkout state passed six paths in each of two variants.');
