const assert=require('node:assert/strict')
const f=require('../docs/lab/finance.js')
for(const rate of [-4,0,5,7]){
 const a=f.simulate({rate})
 for(const x of a.points) assert(Math.abs(x.cash-f.formula(10000,1500,f.monthly(rate),x.t))<1e-5)
}
const ref=require('../micro/raw.json')
for(const [k,p] of Object.entries({base:{},saving:{income:3500,save:2000},return:{rate:7},
    fixed:{inflation:2,real:true},tax:{tax:20},fee:{fee:1},zero:{rate:0}}))
  assert.equal(f.simulate({...p,months:720}).hit,ref.scenarios[k].month)
assert.equal(f.simulate({other:1e6}).hit,0)
assert.equal(f.simulate({cash:0,income:0}).failed,1)
assert.equal(f.simulate({debt:500,payment:100,months:1}).end.debt,400)
assert.deepEqual(f.monte({},10,7),f.monte({},10,7))
for(const name of Object.keys(f.scenarios)) {
 const r=f.simulate({tax:10,fee:1},name)
 assert(Math.abs(r.own+r.gains-r.taxes-r.fees-r.end.cash)<1e-6)
}
