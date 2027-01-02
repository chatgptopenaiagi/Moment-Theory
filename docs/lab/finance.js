// Annual effective rates expressed in percentage points. No network dependencies.
const Finance = (() => {
  const defaults = {cash:10000,other:0,income:3000,bills:1500,save:1500,debt:0,
    apr:0,payment:0,rate:5,inflation:0,tax:0,fee:0,months:360,goal:1000000,
    growth:0,gapStart:12,gap:0,lossMonth:12,loss:0,real:false,hours:120}
  const monthly = r => Math.expm1(Math.log1p(r/100)/12)
  function formula(c,p,r,n) {
    if (r === 0) return c+n*p
    const x = n*Math.log1p(r)
    return c*Math.exp(x)+p*Math.expm1(x)/r
  }
  const scenarios = {
    base:{}, favorable:{rate:2,growth:1}, moderate:{rate:-1,inflation:1},
    adverse:{rate:-4,inflation:2,gap:3}, crisis:{rate:-9,inflation:4,gap:9,loss:5000}
  }
  function rng(seed) {
    let state=seed>>>0
    return () => ((state=(Math.imul(1664525,state)+1013904223)>>>0)+0.5)/4294967296
  }
  function shock(random) {
    const z=()=>Math.sqrt(12)*(random()-.5)
    const shared=z()
    return {returnShock:.025*shared+.035*z(),pay:1+.04*shared+.04*z(),
      price:-.001*shared+.002*z(),job:random()<(shared< -1?.012:.002),
      loss:random()<.004?1200:0}
  }
  function simulate(input={},scenario='base',random=null,plan=[]) {
    const p={...defaults,...input}
    const s=scenarios[scenario]
    if (!s || !Number.isInteger(p.months)||p.months<1||p.months>1200 ||
        Object.keys(defaults).some(k=>k!=='real'&&!Number.isFinite(p[k])) ||
        ['cash','other','income','bills','save','debt','payment','loss','gap','hours','apr'].some(k=>p[k]<0) ||
        p.goal<=0||p.tax<0||p.tax>100||p.fee<0||p.fee>=100) throw Error('input')
    const adj=k=>p[k]+(s[k]||0)
    if(['rate','growth','inflation'].some(k=>adj(k)<=-100)) throw Error('rate')
    const r=monthly(adj('rate')), growth=1+monthly(adj('growth')), price=monthly(adj('inflation'))
    const interest=monthly(p.apr), charge=-monthly(-p.fee)
    let cash=p.cash,debt=p.debt,index=1,hit=null,failed=null,job=0
    let deposit=0,gains=0,fees=0,taxes=0,service=0,spent=0,earnings=0
    const points=[]
    function record(t) {
      const wealth=cash+p.other-debt
      const value=p.real?wealth/index:wealth
      if(!Number.isFinite(value)) throw Error('range')
      if(hit===null && failed===null && value>=p.goal) hit=t
      points.push({t,cash,debt,wealth,value,real:wealth/index,index})
    }
    record(0)
    for(let t=1;t<=p.months;t++) {
      const e=random?shock(random):{pay:1,price:0,returnShock:0,job:false,loss:0}
      if(e.job) job=3
      const off=job>0 || (t>=p.gapStart && t<p.gapStart+adj('gap'))
      if(job) job--
      index*=Math.max(.01,1+price+e.price)
      const income=off?0:p.income*growth**(t-1)*e.pay
      earnings+=income
      debt*=1+interest
      const paid=Math.min(debt,p.payment)
      debt-=paid
      service+=paid
      const gain=cash*Math.max(-1,r+e.returnShock)
      const tax=Math.max(0,gain)*p.tax/100
      const fee=(cash+gain-tax)*charge
      gains+=gain; fees+=fee; taxes+=tax
      const surplus=income-p.bills-paid
      // Unallocated labor income is consumed. Incremental project proceeds are retained.
      let flow=Math.min(p.save,surplus)-e.loss-(t===p.lossMonth?adj('loss'):0)
      for(const a of plan) {
        if(a.start===t) {flow-=a.cost; spent+=a.cost}
        if(t>a.start+a.delay && t<=a.start+a.delay+a.life)
          flow+=(a.success?a.benefit:0)-a.running
      }
      deposit+=flow
      cash+=gain-tax-fee+flow
      if(cash<0) failed=t
      record(t)
      if(failed!==null) break
    }
    return {points,hit,failed,deposit,gains,fees,taxes,spent,service,earnings,
      own:p.cash+deposit,end:points.at(-1)}
  }
  function monte(input,n,seed,plan=[]) {
    if(!Number.isInteger(n)||n<1||n>10000) throw Error('sample')
    const rows=[]
    for(let i=0;i<n;i++) {
      const rand=rng((seed+Math.imul(i,2654435761))>>>0)
      const outcomes=rng((seed^0xdeadbeef)+Math.imul(i,2246822519))
      const draw=plan.map(a=>({...a,success:outcomes()<a.prob}))
      const r=simulate(input,'base',rand,draw)
      rows.push({hit:r.hit,failed:r.failed,value:r.end.value,last:r.end.t})
    }
    const p=rows.filter(x=>x.hit!==null).length/n
    const z=1.96,d=1+z*z/n,m=(p+z*z/(2*n))/d,h=z*Math.sqrt((p*(1-p)+z*z/(4*n))/n)/d
    const finals=rows.filter(x=>x.failed===null).map(x=>x.value).sort((a,b)=>a-b)
    return {p,ci:[Math.max(0,m-h),Math.min(1,m+h)],risk:1-finals.length/n,
      quantiles:[.1,.5,.9].map(q=>finals[Math.floor(q*(finals.length-1))]??null),rows}
  }
  return {defaults,monthly,formula,simulate,scenarios,monte,rng}
})()
if(typeof module!=='undefined') module.exports=Finance
