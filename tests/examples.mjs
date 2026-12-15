// Run only against the trusted examples from this checkout.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const script = file => fs.readFileSync(file, 'utf8').split('<script>')[1].split('</script>')[0];
const elements = new Map();
const get = id => {
  if (!elements.has(id)) elements.set(id, {focus(){},classList:{toggle(){}}});
  return elements.get(id);
};
const demo = fs.readFileSync('docs/index.html','utf8');
vm.runInNewContext(script('docs/index.html'), {document:{getElementById:get,querySelector:get}});
for (const id of elements.keys()) assert(demo.includes(id==='progress'?'<progress':'id="'+id+'"'));
const next = () => get('next').onclick();
assert.equal(get('state').textContent,'Reserved');
next();
assert.equal(get('state').textContent,'Available');
next(); next();
assert.equal(get('next').textContent,'Undo release');
next();
assert.equal(get('details').textContent,'19:30 · Lina · 4 guests');
assert.equal(get('state').textContent,'Booking restored');
next(); next();
assert.match(get('details').textContent,/0 merges/);
assert.equal(get('later').hidden,false);
next();
assert.equal(get('name').textContent,'PHONE-1 · Phone entry');
assert.match(get('details').textContent,/last table/);
assert.equal(get('later').hidden,true);
get('back').onclick();
get('later').onclick();
assert.equal(get('name').textContent,'PHONE-1 · Online only');
assert.match(get('state').textContent,/No merge/);
assert.equal(get('progress').value,8);
get('back').onclick();
get('back').onclick();
assert.equal(get('state').textContent,'Merges and pushes wait');
get('reset').onclick();
assert.equal(get('progress').value,1);
for(let i=0;i<8;i++) next();
assert(get('back').disabled);
console.log('Booking demo passed all eight steps, both decisions, Back, Restart and replay.');
const checkout = script('skills/mock/example.html').split('function find()')[0];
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
