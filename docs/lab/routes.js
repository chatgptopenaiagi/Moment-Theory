const Routes = ((f)=>{
  // Hypothetical terms for stress testing. No claims of actual market demand.
  const terms=[
    ['education',2400,6,120,600,100,.65,120,[],['skill']],
    ['ai',180,1,16,120,35,.45,18,['compute'],['ai']],
    ['venture',3500,5,100,900,300,.35,36,['business'],['product']],
    ['automation',400,2,32,120,20,.75,36,['tech'],['automation']],
    ['ip',800,4,60,300,50,.25,24,['skill'],['rights']],
    ['investment',500,1,4,15,1,.50,48,[],['reserve']],
    ['research',100,2,20,0,0,.60,12,[],['knowledge']],
    ['service',500,3,40,450,60,.60,24,['skill'],['specialist']],
    ['cooperate',200,1,12,90,25,.55,18,[],['compute']],
    ['software',650,4,64,420,90,.45,24,['tech'],['product']],
    ['mobile',350,3,30,220,65,.40,18,['product'],['app']],
    ['digital',100,1,12,100,10,.50,18,['rights'],['product']],
    ['engineering',700,3,40,350,80,.55,24,['tech'],['skill']],
    ['production',1900,3,75,500,170,.40,18,['product'],['stock']],
    ['trade',500,1,24,190,90,.45,12,['stock'],['business']],
    ['saving',0,0,2,45,0,.80,12,[],['buffer']]
  ]
  const catalog=terms.map(([id,cost,delay,hours,benefit,running,prob,life,needs,gives],i)=>({
    id,cost,delay,hours,benefit,running,prob,life,needs,gives,open:1+i%3,close:13+i%6,
    legal:'simulation-only',evidence:'fixture-'+i,verify:1,expiry:7+i%4,
    reversible:cost===0,clients:null,demand:null,competition:null,verifiedOn:null,
    failure:'no benefit, costs persist',status:'SYNTHETIC'
  }))
  const profiles={
    zero:{cash:0},low:{income:1250,bills:1200},stable:{},debt:{debt:30000,apr:8,payment:650},
    technical:{tags:['tech']},compute:{tags:['compute']},business:{tags:['business']},
    capital:{cash:100000},limited:{hours:4},ai:{tags:['ai','compute','tech']}
  }
  function access(o,p,t,tags=p.tags||[]) {
    return o.legal==='simulation-only' && t>=o.open && t<o.close && p.cash>=o.cost &&
      p.hours>=o.hours && o.needs.every(x=>tags.includes(x)) &&
      !(p.debt>0 && (p.income-p.bills<p.payment || p.payment<=p.debt*f.monthly(p.apr)))
  }
  function plans(p) {
    const paths=[[]]
    // Conservative initial budgets. Reserve all setup costs, no speculative borrowing.
    for(const path of paths) {
      if(path.length===2) continue
      const tags=[...(p.tags||[]),...path.flatMap(a=>a.gives)]
      const last=path.at(-1)
      for(const o of catalog) {
        const start=Math.max(o.open,last?last.start+last.delay+1:1)
        const rem={...p,cash:p.cash-path.reduce((s,a)=>s+a.cost,0),
          hours:p.hours-path.reduce((s,a)=>s+a.hours,0)}
        if(start>p.months||path.some(a=>a.id===o.id)||!access(o,rem,start,tags)) continue
        paths.push([...path,{...o,start,success:true}])
      }
    }
    return paths
  }
  const dominates=(x,y)=>x.every((v,i)=>v<=y[i])&&x.some((v,i)=>v<y[i])
  function front(rows,axes) {
    const vec=r=>axes.map(k=>r[k])
    return rows.map(r=>({...r,dominated:rows.some(q=>dominates(vec(q),vec(r)))}))
  }
  function explore(p,n=40,seed=15003,axes=['cost','hours','miss','risk','time']) {
    const sum=(path,k)=>path.reduce((s,a)=>s+a[k],0)
    return front(plans(p).map(path=>{
      const run=f.monte(p,n,seed,path)
      const hits=run.rows.filter(r=>r.hit!==null)
      const name=path.map(a=>a.id).join(' → ')||'base'
      return {name,path,cost:sum(path,'cost'),hours:sum(path,'hours'),miss:1-run.p,
        risk:run.risk,time:hits.length?hits.reduce((s,r)=>s+r.hit,0)/hits.length:p.months+1,
        complexity:path.length,irreversible:path.filter(a=>!a.reversible).length,
        work:run.rows.reduce((s,r)=>s+r.last,0),burden:sum(path,'running'),
        unstable:path.reduce((s,a)=>s+a.prob*(1-a.prob)*a.benefit**2,0)}
    }),axes)
  }
  return {catalog,profiles,access,plans,front,dominates,explore}
})(typeof module==='undefined'?Finance:require('./finance.js'))
if(typeof module!=='undefined') module.exports=Routes
