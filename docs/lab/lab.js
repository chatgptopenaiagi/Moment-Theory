'use strict'
const $=k=>document.getElementById(k)
const langs=['en','ro','de']
const lang=new URLSearchParams(location.search).get('lang')
const i=Math.max(0,langs.indexOf(lang))
const tr=s=>s.split('|')[i]??s.split('|')[0]
document.documentElement.lang=langs[i]
$('home').href='../'+['index','ro','de'][i]+'.html'
const fmt=(n,k=0)=>n==null?'—':n.toLocaleString(['en-IE','ro-RO','de-DE'][i],{maximumFractionDigits:k})
const eur=n=>fmt(n)+' €',pct=n=>fmt(100*n,1)+'%'
const names='Education|Educație|Bildung;AI|IA|KI;Enterprise|Antreprenoriat|Unternehmen;Automation|Automatizare|Automatisierung;IP|Proprietate intelectuală|Schutzrechte;Investment|Investiții|Anlage;Research|Cercetare|Forschung;Services|Servicii|Dienstleistungen;Cooperation|Cooperare|Kooperation;Software;Mobile apps|Aplicații mobile|Mobile Apps;Digital goods|Produse digitale|Digitale Produkte;Engineering|Inginerie|Technik;Production|Producție|Produktion;Trade|Comerț|Handel;Saving|Economisire|Sparen'.split(';').map(tr)
const profileNames='Zero capital|Fără capital|Ohne Kapital;Low income|Venit redus|Niedriges Einkommen;Stable|Stabil|Stabil;Debt|Datorii|Schulden;Technical|Tehnic|Technik;Compute|Calcul|Rechenressourcen;Business|Afaceri|Unternehmen;Capital|Capital|Kapital;Limited time|Timp limitat|Wenig Zeit;AI|IA|KI'.split(';').map(tr)
const scenarioNames='Base|Bază|Basis;Favorable|Favorabil|Günstig;Moderate|Moderat|Moderat;Adverse|Nefavorabil|Ungünstig;Crisis|Criză|Krise'.split(';').map(tr)
const labels={cash:'Liquid capital|Capital lichid|Liquidität',income:'Monthly net pay|Venit net lunar|Nettoeinkommen',bills:'Monthly expenses|Cheltuieli lunare|Monatsausgaben',save:'Monthly saving cap|Plafon economisit lunar|Spargrenze pro Monat',goal:'Target|Obiectiv|Ziel',months:'Months|Luni|Monate',rate:'Annual return %|Randament anual %|Jahresrendite %',inflation:'Inflation %|Inflație %|Inflation %',other:'Other assets|Alte active|Sonstiges Vermögen',debt:'Debt|Datorii|Schulden',apr:'Debt rate %|Dobândă anuală %|Kreditzins %',payment:'Monthly payment|Rată lunară|Monatsrate',growth:'Pay growth %|Creștere venit %|Einkommensanstieg %',tax:'Tax on gains %|Taxă pe câștig %|Gewinnsteuer %',fee:'Annual fee %|Comision anual %|Jahresgebühr %',gapStart:'First unpaid month|Prima lună fără venit|Ab Monat ohne Lohn',gap:'Unpaid months|Luni fără venit|Monate ohne Lohn',lossMonth:'Shock month|Luna șocului|Verlustmonat',loss:'Unexpected cost|Cost neprevăzut|Unerwartete Kosten',hours:'Hours available|Ore disponibile|Verfügbare Stunden'}
const title='Economic Accessibility Lab'
const num=(k)=>'<label>'+tr(labels[k])+'<input id="'+k+'" type="number" required step="'+(['gapStart','gap','lossMonth','months'].includes(k)?1:'any')+'" min="'+(['rate','growth','inflation'].includes(k)?-80:['months','gapStart','lossMonth','goal'].includes(k)?1:0)+'" max="'+(['rate','growth','inflation','tax','apr'].includes(k)?100:k==='fee'?99:['months','gapStart','gap','lossMonth'].includes(k)?1200:1e12)+'" value="'+Finance.defaults[k]+'"></label>'
const select=(id,label,opts,index=0)=>'<label>'+tr(label)+'<select id="'+id+'">'+opts.map((v,k)=>'<option '+(index===k?'selected':'')+'>'+tr(v)+'</option>').join('')+'</select></label>'
const stats=items=>'<div class="stats">'+items.map(([label,val])=>'<div>'+tr(label)+'<b>'+val+'</b></div>').join('')+'</div>'
const table=(headers,rows)=>'<div class="scroll" tabindex="0"><table><thead><tr>'+headers.map(h=>'<th>'+tr(h)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(cell=>'<td>'+cell+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'
const h=(n,s)=>'<small>0'+n+' / V15</small><h2>'+tr(s)+'</h2>'
const p=s=>'<p>'+tr(s)+'</p>'
const keys=Object.keys(labels)
const repo='https://github.com/chatgptopenaiagi/Moment-Theory/blob/research/v15-recovery/v15/'
$('app').innerHTML='<div class="hero"><div class="eyebrow">V15.0 · '+tr('Offline simulator|Simulator local|Lokale Simulation')+'</div><h1>'+title+'</h1>'+
 p('When can net worth cross a threshold? All inputs are hypothetical. Data stay in this page. No transactions or advice.|Când poate averea netă să depășească un prag? Datele ipotetice rămân în pagină. Fără tranzacții sau recomandări.|Wann erreicht das Nettovermögen einen Schwellenwert? Hypothetische Daten bleiben auf dieser Seite. Keine Transaktionen oder Beratung.')+
 '<nav>'+['Capital','Risk|Risc|Risiko','Routes|Trasee|Pfade','Evidence|Dovezi|Evidenz','Reports|Rapoarte|Berichte'].map((label,j)=>'<a href="#s'+j+'">'+tr(label)+'</a>').join('')+'</nav></div>'+
 '<div class="grid"><aside><h2>'+tr('Observer · EUR|Observator · EUR|Beobachter · EUR')+'</h2>'+
 select('profile','Synthetic preset|Profil sintetic|Beispielprofil',profileNames,2)+keys.slice(0,8).map(num).join('')+
 '<label><input type="checkbox" id="real"> '+tr('Today’s purchasing power|Puterea de cumpărare actuală|Heutige Kaufkraft')+'</label>'+
 '<details><summary>'+tr('Debt, fees and shocks|Datorii, costuri și șocuri|Schulden, Kosten, Schocks')+'</summary>'+keys.slice(8).map(num).join('')+'</details>'+
 '<button id="run">'+tr('Calculate|Calculează|Berechnen')+' →</button><p role="alert" id="error"></p>'+
 p('Annual effective rates. Deposits at month end. Extra surplus is spent. Negative cash stops a path.|Rate anuale efective. Depuneri la sfârșit de lună. Surplusul peste plafon este consumat. Soldul lichid negativ oprește traseul.|Effektive Jahresraten. Einzahlung am Monatsende. Überschuss wird ausgegeben. Negative Liquidität beendet den Pfad.')+'</aside>'+
 '<div class="panel"><section id="s0">'+h(1,'Net worth over time|Evoluția averii nete|Nettovermögen im Zeitverlauf')+'<div aria-live="polite" id="capital"></div></section>'+
 '<section id="s1">'+h(2,'Risk · Monte Carlo')+select('samples','Paths|Simulări|Pfade',['100','500','1000'],2)+'<div id="risk"></div></section>'+
 '<section id="s2">'+h(3,'Routes · Pareto|Trasee · Pareto|Pfade · Pareto')+
 select('axes','Priorities|Priorități|Prioritäten',['Cost + time + risk|Cost + timp + risc|Kosten + Zeit + Risiko','Time + success|Timp + succes|Zeit + Erfolg','Hours + liquidity risk|Ore + risc de lichiditate|Stunden + Liquiditätsrisiko','All ten proxies|Toți cei zece indicatori|Alle zehn Kriterien'])+
 '<button id="routes">'+tr('Compare paths|Compară trasee|Pfade vergleichen')+'</button><div id="paths"></div></section>'+
 '<section id="s3">'+h(4,'Opportunity registry · MIDE|Registru de oportunități · MIDE|Möglichkeiten · MIDE')+select('offer','Category|Categorie|Kategorie',names)+
 select('source','Evidence|Dovezi|Belege',['Simulation|Simulare|Simulation','Missing|Lipsă|Fehlend','Conflict|Conflict|Konflikt','Blocked|Blocat|Gesperrt'])+
 '<label>'+tr('Month|Luna|Monat')+' <output id="tick"></output><input id="month" type="range" min="0" max="20" value="3"></label><div id="evidence"></div></section>'+
 '<section id="s4">'+h(5,'AI productivity · Reports|Productivitate IA · Rapoarte|KI-Produktivität · Berichte')+
 p('Eight synthetic checks. Direct arithmetic 8/8, local Qwen3 4/8, checked model 8/8. Human labor and sales unmeasured.|Opt verificări sintetice. Calcul direct 8/8, Qwen3 local 4/8, model verificat 8/8. Munca umană și vânzările nu au fost măsurate.|Acht synthetische Prüfungen. Direkt 8/8, Qwen3 lokal 4/8, geprüft 8/8. Keine Messung von menschlicher Arbeit oder Umsatz.')+
 p('With equal evidence all policies tied. Full MIDE took longer than the expiry journal.|Cu dovezi identice toate strategiile au fost la egalitate. MIDE complet a durat mai mult decât jurnalul cu expirare.|Bei gleicher Evidenz Gleichstand. MIDE war langsamer als das Ablaufjournal.')+
 '<h3>'+tr('What can two readings establish?|Ce putem stabili din două citiri?|Was ergeben zwei Abfragen?')+'</h3>'+
 p('Separate finite study. Choose the hidden conditions and read limit. Every unresolved case is an abstention. No wrong verdicts.|Studiu finit separat. Alege numărul de condiții ascunse și limita de citiri. Fiecare caz nerezolvat este o abținere. Niciun verdict greșit.|Separate endliche Studie. Anzahl unbekannter Bedingungen und Abfragelimit wählen. Offene Fälle sind Enthaltungen. Keine Fehlurteile.')+
 select('slice','Hidden conditions / read limit|Condiții ascunse / limită de citiri|Unbekannte Bedingungen / Abfragelimit',Object.keys(comparisons),Object.keys(comparisons).indexOf('4/2'))+
 '<div id="coverage" aria-live="polite"></div>'+
 p('Full MIDE and dynamic programming tied on every slice. No speed comparison in this study.|MIDE complet și programarea dinamică au fost la egalitate în fiecare grup. Acest studiu nu compară viteza.|Vollständiges MIDE und dynamische Programmierung lagen in jeder Gruppe gleichauf. Kein Laufzeitvergleich in dieser Studie.')+
 '<nav>'+[['Study|Studiu|Studie','frontier/README.md'],['Report|Raport|Bericht',['README','ro','de'][i]+'.md'],['PDF','brief.pdf'],['Protocol','TRIALS.md'],['JSON','summary.json']].map(([l,u])=>'<a href="'+repo+u+'">'+tr(l)+'</a>').join('')+'</nav></section></div></div>'
function coverage(){
  const data=comparisons[$('slice').value]
  const labels={B:'Journal|Jurnal|Journal',I:'MIDE Lite',H:'MIDE',
    fixed:'Fixed order|Ordine fixă|Feste Folge',DP:'Dynamic programming|Programare dinamică|Dynamische Programmierung'}
  $('coverage').innerHTML=table(['Method|Metodă|Verfahren','Certified|Certificate|Bestätigt','Open|Deschise|Offen','Reads|Citiri|Abfragen'],
    Object.entries(data).map(([arm,[ok,open,reads]])=>[
      tr(labels[arm]),'<meter min="0" max="'+(ok+open)+'" value="'+ok+'"></meter> '+ok+' / '+(ok+open),open,reads]))
}
$('slice').onchange=coverage
coverage()
const colors=['var(--blue)','var(--purple)','var(--soft)','var(--warn)','var(--ink)']
const hit='First hit · month|Prima atingere · luna|Erster Treffer · Monat'
const miss='Shortfall|Deficit|Liquiditätslücke'
const time='Month|Lună|Monat'
function plot(runs,input){
  const values=runs.flatMap(r=>r.points.map(x=>x.value))
  const hi=Math.max(input.goal,...values),lo=Math.min(0,...values)
  const y=v=>212-180*(v-lo)/(hi-lo)
  const x=t=>94+580*t/input.months
  let svg='<svg role="img" aria-label="'+tr('Net worth|Avere netă|Nettovermögen')+'" viewBox="0 0 700 250">'
  for(let j=0;j<=4;j++) {
    const n=lo+(hi-lo)*j/4
    svg+='<path d="M94 '+y(n)+'H674" stroke="var(--edge)"/><text x="88" y="'+(y(n)+5)+'" text-anchor="end">'+new Intl.NumberFormat(langs[i],{notation:'compact'}).format(n)+'</text>'
    svg+='<text text-anchor="middle" x="'+x(input.months*j/4)+'" y="239">'+fmt(input.months*j/4,1)+'</text>'
  }
  svg+='<path d="M94 '+y(input.goal)+'H674" stroke="var(--ink)" stroke-dasharray="4 6"/>'
  for(let j=runs.length-1;j>=0;j--) {
    const r=runs[j]
    svg+='<polyline fill="none" stroke="'+colors[j]+'" stroke-width="'+(j?2:4)+'" points="'+r.points.map(a=>x(a.t)+','+y(a.value)).join(' ')+'"/>'
    if(r.hit!=null) svg+='<circle cx="'+x(r.hit)+'" cy="'+y(r.points[r.hit].value)+'" fill="'+colors[j]+'" r="5"/>'
  }
  return svg+'</svg>'
}
let current
function capital(){
  const runs=Object.keys(Finance.scenarios).map(k=>Finance.simulate(current,k))
  const b=runs[0],end=b.end
  const variants=[{save:current.save+500},{rate:current.rate+2}]
  $('capital').innerHTML=stats([[hit,b.hit??'—'],['Net · EUR',eur(end.wealth)],['Real|Real|Real',eur(end.real)],[miss,b.failed??'—']])+
    plot(runs,current)+p('EUR × months · dashed target · — outside the observed path|EUR × luni · prag punctat · — în afara traseului observat|EUR × Monate · Ziel gestrichelt · — außerhalb des Pfads')+
    table(['Scenario|Scenariu|Szenario',hit,miss,'EUR'],runs.map((r,j)=>['<span style="color:'+colors[j]+'">● '+scenarioNames[j]+'</span>',r.hit??'—',r.failed??'—',eur(r.end.value)]))+
    stats([['Own net funding|Capital propriu net|Eigenmittel',eur(b.own)],['Gross gains|Câștig brut|Bruttoertrag',eur(b.gains)],['Tax|Taxe|Steuern',eur(b.taxes)],['Fees|Comisioane|Gebühren',eur(b.fees)],['Debt|Datorii|Schulden',eur(end.debt)],['Inflation',eur(end.wealth-end.real)]])+
    p('Balances at the last simulated month. The saving cap cannot create income.|Solduri în ultima lună simulată. Plafonul economisirii nu creează venit.|Stände im letzten simulierten Monat. Die Spargrenze erzeugt kein Einkommen.')+
    table(['Sensitivity|Sensibilitate|Sensitivität',hit],variants.map((v,k)=>[tr(k?'Return +2 pp|Randament +2 pp|Rendite +2 Pp.':'Saving cap +500 €|Plafon +500 €|Spargrenze +500 €'),Finance.simulate({...current,...v}).hit??'—']))
}
function risk(){
  if(!current) return
  const n=Number($('samples').value),r=Finance.monte(current,n,15002)
  const bins=Array(10).fill(0)
  for(const a of r.rows) if(a.hit!=null) bins[Math.max(0,Math.ceil(a.hit/current.months*10)-1)]++
  $('risk').innerHTML=stats([['P(hit)',pct(r.p)],['Wilson 95%',r.ci.map(pct).join(' – ')],[miss,pct(r.risk)],['Seed',15002]])+
    '<svg role="img" aria-label="'+tr(hit)+'" viewBox="0 0 700 165">'+bins.map((v,k)=>{
      const h=v*100/Math.max(1,...bins)
      return '<rect x="'+(70*k+10)+'" y="'+(127-h)+'" width="50" height="'+h+'" fill="var(--purple)"/><text x="'+(70*k+35)+'" y="'+(120-h)+'" text-anchor="middle">'+v+'</text><text x="'+(70*k+35)+'" y="155" text-anchor="middle">'+((k+1)*10)+'%</text>'
    }).join('')+'</svg>'+
    p('Hits by tenth of horizon. Correlated synthetic pay, returns, inflation and job loss. Conditional frequencies only. Final EUR quantiles exclude paths stopped for shortfall.|Atingeri pe zecimi de orizont. Venit, randament, inflație și șomaj sintetice corelate. Frecvențe condiționate de model. Cuantilele finale exclud traseele oprite pentru deficit.|Treffer je Zehntel der Laufzeit. Synthetische korrelierte Einkommen, Renditen, Inflation und Arbeitslosigkeit. Nur Modellhäufigkeiten. Endquantile ohne abgebrochene Pfade.')+
    stats(r.quantiles.map((v,j)=>[['P10','P50','P90'][j],v===null?'—':eur(v)]))
}
function evidence(){
  if(!current) return
  const o=Routes.catalog[$('offer').selectedIndex],t=Number($('month').value)
  const d=Evidence.diagnose(o,current,t,['fixture','missing','conflict','illegal'][$('source').selectedIndex])
  $('tick').textContent=t
  $('evidence').innerHTML='<h3>'+d.decision+' · '+d.status+'</h3>'+
    p('Synthetic only. No verified customers, demand, legal clearance or competitors. A missing proof requires review. The time slider uses a frozen observer.|Doar ipoteze. Clienți, cerere, permisiuni legale și concurență neverificate. Dovezile lipsă cer reevaluare. Profilul rămâne fix la deplasarea în timp.|Nur Simulation. Keine bestätigten Kunden, Nachfrage, Rechtsfreigabe oder Wettbewerber. Fehlende Belege erfordern Prüfung. Das Profil bleibt beim Zeitwechsel konstant.')+
    '<div style="height:14px;background:var(--edge);position:relative"><div style="background:var(--purple);margin-left:'+5*o.open+'%;width:'+5*(o.close-o.open)+'%;height:100%"></div><div style="position:absolute;background:var(--ink);width:3px;height:22px;top:-4px;left:'+t*5+'%"></div></div>'+
    stats([['Window|Fereastră|Fenster','['+o.open+', '+o.close+')'],['Expiry|Expirare|Ablauf',o.expiry],['F / A',Number(d.feasible)+' / '+Number(d.accessible)],['tF / tA / tK',[d.tF,d.tA,d.tK].map(v=>v??'—').join(' / ')],
      ['Setup|Inițial|Start',eur(o.cost)],['Hours|Ore|Stunden',o.hours],['Launch delay|Pregătire|Vorlauf',o.delay+' m'],['Duration|Durată|Dauer',o.life+' m'],
      ['Monthly cost|Cost lunar|Monatskosten',eur(o.running)],['If successful / m|La succes / lună|Bei Erfolg / Monat',eur(o.benefit)],['Failure|Eșec|Fehlschlag',pct(d.risk)],
      ['E[net]¹',eur(d.profit)],['Requirements|Cerințe|Voraussetzungen',o.needs.join(', ')||'—'],['Utility|Utilitate|Nutzen','?'],['Reads|Citiri|Abfragen',o.verify]])+
      p('¹ Undiscounted lifetime surplus under hypothetical terms. Failure keeps expenses. No sale or transfer.|¹ Surplus ipotetic pe durata beneficiului, neactualizat. Costurile continuă la eșec. Fără vânzări sau transferuri.|¹ Hypothetischer Überschuss ohne Abzinsung. Kosten bleiben bei Misserfolg. Keine Verkäufe oder Überweisungen.')
}
function explore(){
  if(!current) return
  const axes=[undefined,['time','miss'],['hours','risk'],['time','miss','hours','risk','cost','complexity','irreversible','work','burden','unstable']][$('axes').selectedIndex]
  const rows=Routes.explore(current,40,15003,axes).sort((a,b)=>Number(a.dominated)-Number(b.dominated))
  const name=a=>a.path.map(x=>names[Routes.catalog.findIndex(o=>o.id===x.id)]).join(' → ')||scenarioNames[0]
  $('paths').innerHTML=p('40 draws per plan. ◆ Pareto, × dominated. Mean month among hits only. No hit is shown as —. Setup is reserved in advance. Hypothetical terms, including unverified offers.|40 de simulări pe plan. ◆ Pareto, × dominat. Luna medie doar între reușite. — fără atingere. Rezervăm capitalul inițial. Condiții ipotetice, inclusiv oferte neverificate.|40 Läufe pro Plan. ◆ Pareto, × dominiert. Mittlerer Monat nur bei Treffern. — kein Treffer. Startkosten werden reserviert. Hypothetische, ungeprüfte Angebote.')+
    table(['Plan','EUR','h','P(hit)',miss,time],rows.map(a=>[(a.dominated?'× ':'◆ ')+name(a),fmt(a.cost),a.hours,pct(1-a.miss),pct(a.risk),a.miss===1?'—':fmt(a.time,1)]))+
    select('compare','Compare with base if successful|Compară cu baza în caz de succes|Bei Erfolg mit Basis vergleichen',rows.map(name),rows.length>1?rows.findIndex(x=>x.path.length):0)+'<div id="comparePlot"></div>'
  $('compare').onchange=()=>{
    const a=rows[$('compare').selectedIndex]
    const runs=[Finance.simulate(current),Finance.simulate(current,'base',null,a.path)]
    $('comparePlot').innerHTML=plot(runs,current)+stats([[scenarioNames[0],runs[0].hit??'—'],[name(a),runs[1].hit??'—'],['Start',a.path.map(x=>x.start).join(' → ')||'—']])
  }
  $('compare').onchange()
}
function run(scroll=true){
  try{
    const data={...Finance.defaults,...Routes.profiles[Object.keys(Routes.profiles)[$('profile').selectedIndex]]}
    for(const k of keys){
      if(!$(k).checkValidity()) {$(k).closest('details')?.setAttribute('open','');$(k).reportValidity();throw Error('input')}
      data[k]=Number($(k).value)
    }
    current={...data,real:$('real').checked}
    $('error').textContent=''
    $('paths').replaceChildren()
    capital();risk();evidence()
    if(scroll) $('s0').scrollIntoView({block:'nearest'})
  } catch(err) {
    current=null
    $('error').textContent=tr('Check ranges|Verifică limitele|Eingaben prüfen')
    for(const k of ['paths','capital','risk','evidence']) $(k).replaceChildren()
  }
}
$('profile').onchange=()=>{
  const d={...Finance.defaults,...Object.values(Routes.profiles)[$('profile').selectedIndex]}
  for(const k of keys) $(k).value=d[k]
  run()
}
for(const id of [...keys,'real']) $(id).oninput=()=>{
  current=null
  $('error').textContent=tr('Recalculate after editing|Recalculează după modificări|Nach Änderungen neu berechnen')
  for(const k of ['paths','capital','risk','evidence']) $(k).replaceChildren()
}
$('run').onclick=run
$('month').oninput=$('offer').onchange=$('source').onchange=evidence
$('samples').onchange=risk
$('axes').onchange=$('routes').onclick=explore
run(false)
