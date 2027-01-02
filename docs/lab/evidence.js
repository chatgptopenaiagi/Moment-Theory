// Evidence gates the displayed decision, never edits the hypothetical physical path.
const Evidence = ((r)=>{
  const excluded=['ponzi','fraud','evasion','manipulation','illegal','guaranteed','debt']
  function diagnose(o,p,t,source='fixture') {
    const blocked=excluded.includes(source)||o.legal!=='simulation-only'
    const first=o.open,receipt=first+1
    const feasible=t>=first&&t<o.close&&!blocked
    const accessible=feasible&&r.access(o,p,t)
    const status=blocked?'BLOCKED':source==='missing'||t<receipt?'UNKNOWN':
      source==='conflict'?'CONFLICT':t>=o.expiry?'STALE':'MODEL_ONLY'
    const surplus=(o.benefit*o.prob-o.running)*o.life-o.cost
    const start=Array.from({length:o.close},(_,k)=>k).find(k=>r.access(o,p,k))
    return {feasible,accessible,status,reevaluate:status!=='MODEL_ONLY',risk:1-o.prob,
      verification:o.verify,profit:surplus,utility:null,commercialEvidence:null,
      tF:blocked?null:first,tA:blocked?null:start??null,
      tK:status==='MODEL_ONLY'&&accessible?receipt:null,
      decision:blocked?'BLOCKED':!accessible?'INACCESSIBLE_IN_MODEL':status==='MODEL_ONLY'?'SIMULATE':'UNKNOWN'}
  }
  return {diagnose,excluded}
})(typeof module==='undefined'?Routes:require('./routes.js'))
if(typeof module!=='undefined') module.exports=Evidence
