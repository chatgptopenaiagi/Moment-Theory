const f=require('../docs/lab/finance.js'),r=require('../docs/lab/routes.js')
const p={...f.defaults,months:300}
const profiles={}
for(const [id,fields] of Object.entries(r.profiles)){
 const a={...p,...fields}
 const paths=r.explore(a,40,15003)
 profiles[id]={windows:r.catalog.map(o=>[o.id,r.access(o,a,o.open)?[o.open,o.close]:null]),
  paths:paths.map(({path,...rest})=>({...rest,hit:f.simulate(a,'base',null,path).hit}))}
}
const scenario={}
for(const s of Object.keys(f.scenarios)){
 const {points,...summary}=f.simulate({},s)
 scenario[s]=summary
}
console.log(JSON.stringify({profiles,scenario,monte:f.monte({},1000,15002)},null,1))
