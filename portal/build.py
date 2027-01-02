"""Render the three editions of the research guide for GitHub and Pages."""
from html import escape
from figures import LANGS, ROOT, NAMES, SCORES, build
from art import art
from adversarial import add

REPO = 'https://github.com/chatgptopenaiagi/Moment-Theory'
SITE = 'https://chatgptopenaiagi.github.io/Moment-Theory/'
PAGES = ['index.html','ro.html','de.html']
BOOKS = ['README.md','README.ro.md','README.de.md']
LANGUAGE = ['English','Română','Deutsch']
FOUNDER = 'Founder and Concept Originator — Mihai-Bogdan Simion'
QUOTE = '“Impossibility is a mathematical moment, bordered by space and time, inside the macro, micro and quantum realms.”'


def render(i, lang):
    def tr(line):
        fields = line.split('|')
        assert len(fields) in (1,3), line
        return fields[i] if len(fields)>1 else line

    def anchor(url, label):
        return f'<a href="{url}">{escape(label)}</a>'

    def links(*pairs):
        md.append(' · '.join(f'[{tr(k)}]({v})' for k,v in pairs))
        def destination(v):
            if v.startswith('https:'):
                return v
            if v == 'docs/lab/index.html':
                return lab
            branch = 'research/v15-recovery' if v.startswith(('v15/', 'gate14/', 'micro/')) else 'main'
            return REPO+'/blob/'+branch+'/'+v
        html.append('<p class="links">'+' '.join(anchor(destination(v),tr(k)) for k,v in pairs)+'</p>')

    def para(line):
        md.append(tr(line))
        html.append('<p>'+escape(tr(line))+'</p>')

    def section(key, title):
        title=tr(title)
        if toc:
            html.append('</div></section>')
        toc.append(anchor('#'+key,title))
        html.append(f'<section id="{key}"><div class="copy"><h2><small>{len(toc):02}</small>{title}</h2>')
        md.append('## '+title)

    def figure(name, desc):
        path=f'assets/{name}-{lang}.svg'
        alt=tr(desc)
        html.append(f'</div><figure><a href="{path}"><img loading="lazy" src="{path}" alt="{escape(alt)}"></a></figure><div class="after">')
        md.append(f'![{alt}](docs/{path})')

    goal=tr('When does a goal become accessible, to whom, and when does the evidence catch up?|Când devine accesibil un obiectiv, pentru cine și când apar dovezile?|Wann wird ein Ziel für wen erreichbar und wann liegen die Belege dafür vor?')
    intro=tr('We study how time, resources and knowledge open or close paths to a goal. MIDE is the experimental laboratory of Moment Theory.|Studiem cum timpul, resursele și cunoașterea deschid sau închid căile către un obiectiv. MIDE este laboratorul experimental al Teoriei Momentului.|Wir untersuchen, wie Zeit, Ressourcen und Wissen Wege zu einem Ziel öffnen oder schließen. MIDE ist das Versuchslabor der Moment Theory.')
    html=[]
    toc=[]
    md=['![Moment Theory](docs/assets/banner.svg)', '# MOMENT THEORY · V15.0',FOUNDER, '**'+goal+'**',intro]
    links(*zip(LANGUAGE,BOOKS),(tr('Website|Site|Website'),SITE+PAGES[i]),('PDF','v14/brief.pdf'),('V14.0','v14/README.md'))
    summary=tr('67/67 tests · 26 Lean declarations · 480 symbolic decisions · 160 neural responses|67/67 teste · 26 declarații Lean · 480 de decizii simbolice · 160 de răspunsuri neuronale|67/67 Tests · 26 Lean-Deklarationen · 480 symbolische Entscheidungen · 160 neuronale Antworten')
    lab='lab/index.html?lang='+lang
    labname=tr('Economic Accessibility Lab|Laborator economic|Wirtschaftslabor')
    section('economic','V15 · Economic accessibility|V15 · Accesibilitate economică|V15 · Wirtschaftliche Erreichbarkeit')
    para('A simple expiry journal matched MIDE on all 360 gate decisions and used the same 85 optional reads. The journal was faster with matched evidence. Explore hypothetical wealth trajectories, liquidity constraints and uncertainty offline. No financial advice.|Un jurnal simplu cu expirare a egalat MIDE în toate cele 360 de decizii și a folosit aceleași 85 de citiri opționale. Jurnalul a fost mai rapid la informație egală. Explorați local traiectorii ipotetice, lichiditate și incertitudine. Fără recomandări financiare.|Ein einfaches Journal mit Ablaufprüfung erreichte wie MIDE 360 richtige Entscheidungen bei 85 optionalen Abfragen. Bei gleicher Evidenz war das Journal schneller. Hypothetische Vermögenspfade, Liquidität und Unsicherheit lokal untersuchen. Keine Finanzberatung.')
    para('Follow-up with incomplete information. MIDE and dynamic programming each certified 1496 of 1824 cases with 1386 reads. Open docs/lab/index.html in a downloaded copy.|Studiu cu informații incomplete. MIDE și programarea dinamică au certificat fiecare 1496 din 1824 de cazuri cu 1386 de citiri. Deschideți docs/lab/index.html în copia descărcată.|Folgestudie mit unvollständiger Information. MIDE und dynamische Programmierung bestätigten jeweils 1496 von 1824 Fällen mit 1386 Abfragen. In der heruntergeladenen Kopie docs/lab/index.html öffnen.')
    links((labname,'docs/lab/index.html'),('V15 · 1824','v15/frontier/README.md'),('V15 · PDF','v15/brief.pdf'),('V15',['v15/README.md','v15/ro.md','v15/de.md'][i]),('MICRO · NO-GO','micro/README.md'),('V14 · Audit','gate14/README.md'))
    add(lang,tr,section,para,links,figure)
    section('origins','Origins|Origini|Ursprung')
    md.append('> '+QUOTE)
    html.append('<blockquote>'+QUOTE+'</blockquote>')
    para('The founder’s philosophical hypothesis motivates a testable question. Does an opening coincide with its discovery? A vehicle at 40 km/h travels 8 km in 12 minutes. A 10 km goal requires 15 minutes at that speed, assuming independent battery duration.|Ipoteza filosofică a fondatorului inspiră o întrebare testabilă. Oportunitatea apare odată cu descoperirea ei? La 40 km/h, un vehicul parcurge 8 km în 12 minute. Pentru 10 km sunt necesare 15 minute la aceeași viteză, presupunând că autonomia este independentă de viteză.|Die philosophische Hypothese des Gründers führt zu einer prüfbaren Frage. Fällt eine Gelegenheit mit ihrer Entdeckung zusammen? Bei 40 km/h fährt ein Fahrzeug in 12 Minuten 8 km. Für 10 km braucht es bei gleicher Geschwindigkeit 15 Minuten, sofern die Akkulaufzeit unabhängig ist.')
    links(('V9.0 · Mihai-Bogdan Simion','01-Origins/V9.0.ro.txt'),('Founder · Fondator · Gründer','AUTHORS.md'))
    section('time','Mathematics of access and loss|Matematica accesului și a pierderii|Mathematik der Erreichbarkeit und des Verlusts')
    para('For goal E and observer O, the access window contains all times when O can achieve E. Its boundary marks the temporal frontier. The threshold is the infimum.|Pentru obiectivul E și observatorul O, fereastra cuprinde momentele în care O poate realiza E. Frontiera ei delimitează accesul în timp. Pragul este infimul.|Für Ziel E und Beobachter O umfasst das Zeitfenster alle Zeitpunkte, zu denen O das Ziel erreichen kann. Sein Rand bildet die zeitliche Grenze. Die Schwelle ist das Infimum.')
    md.append(r'$$W_A(E,O)=\{t\ge t_0:A(E,O,t)=1\},\qquad t^*=\inf W_A(E,O)$$')
    html.append('<p class="math"><math><msub><mi>W</mi><mi>A</mi></msub><mo>(</mo><mi>E</mi><mo>,</mo><mi>O</mi><mo>)</mo><mo>=</mo><mtext>{t ≥ t₀ : A(E,O,t) = 1}</mtext></math> <math><msup><mi>t</mi><mo>∗</mo></msup><mo>=</mo><mi>inf</mi><msub><mi>W</mi><mi>A</mi></msub><mo>(</mo><mi>E</mi><mo>,</mo><mi>O</mi><mo>)</mo></math></p>')
    para('For (2, 5] the threshold 2 is never attained. A single instant can be accessible with zero duration. In the discrete example, evidence received at 5 belongs to the missed first episode. The second opening at 5 is confirmed at 6.|Pentru (2, 5] pragul 2 nu este atins. Un moment izolat poate fi accesibil cu durată zero. În exemplul discret, dovada primită la 5 privește primul episod ratat. A doua deschidere, la 5, este confirmată la 6.|Für (2, 5] wird die Schwelle 2 nie angenommen. Ein einzelner zugänglicher Zeitpunkt hat Dauer null. Im diskreten Beispiel gehört der bei 5 erhaltene Beleg zur verpassten ersten Episode. Die zweite Öffnung bei 5 wird bei 6 bestätigt.')
    links(('F15–17','MATHEMATICAL_FOUNDATIONS.md'),('Python','06-Time-and-Space/onset.py'),('JSON','06-Time-and-Space/examples.json'))
    figure('windows','Access, loss and delayed confirmation|Acces, pierdere și confirmare întârziată|Zugang, Verlust und verzögerte Bestätigung')
    section('observer','Observer and model|Observator și model|Beobachter und Modell')
    para('Feasibility F, observer access A and utility U each have separate evidence. A reference path through x can exist while the observer lacks the last transition. In a fixed graph, a path proves access. A closed set containing the start and excluding every goal proves inaccessibility in that model.|Realizabilitatea F, accesibilitatea A și utilitatea U au dovezi distincte. În modelul de referință există un drum prin x, dar observatorului îi lipsește ultima tranziție. Într-un graf fix, un drum dovedește accesul. O mulțime închisă la tranziții care conține startul și exclude toate țintele dovedește inaccesibilitatea în model.|Realisierbarkeit F, Erreichbarkeit A und Nutzen U haben eigene Belege. Im Referenzmodell gibt es einen Weg über x, doch dem Beobachter fehlt der letzte Übergang. Ein Pfad belegt Erreichbarkeit im festen Graphen. Eine unter Übergängen abgeschlossene Menge mit Start und ohne Ziel belegt Unerreichbarkeit im Modell.')
    figure('frontier','O stops at x while L permits E|O se oprește la x, L permite E|O endet bei x, L erlaubt E')
    section('revision','Knowledge revision|Revizuirea cunoașterii|Wissensrevision')
    para('Track real feasibility tᵣ, access tₐ and current confirmation tₖ separately. Measure tₖ − tₐ only within one episode. At tick 2 a backup proof survives withdrawal. At 3 it expires. The verdict becomes STALE without establishing a physical change.|Separăm realizabilitatea tᵣ, accesul tₐ și confirmarea curentă tₖ. Măsurăm tₖ − tₐ doar în același episod. La pasul 2 rămâne o justificare alternativă. La 3 expiră. Verdictul devine STALE fără a dovedi o schimbare fizică.|Wir trennen Realisierbarkeit tᵣ, Zugang tₐ und aktuelle Bestätigung tₖ. Wir messen tₖ − tₐ nur innerhalb einer Episode. Bei Schritt 2 bleibt eine alternative Begründung. Bei 3 verfällt sie. Das Urteil wird STALE, ohne eine physische Änderung zu belegen.')
    links(('Python','v13/revision.py'),('JSON','v13/examples.json'))
    figure('revision','Live supports by tick, 0 → 2 → 1 → 0|Justificări valide pe pas, 0 → 2 → 1 → 0|Gültige Begründungen je Schritt, 0 → 2 → 1 → 0')
    section('lab','V13 · Experimental laboratory|V13 · Laborator experimental|V13 · Versuchslabor')
    md.append('**V13 · '+summary+'**')
    para('Eight policies each faced ten six-step tasks. A correct assertion earns one point. Abstentions earn none. Separately, Qwen2.5-0.5B-Instruct received advice and randomized answer positions. Its choices never controlled the simulator.|Opt strategii au parcurs fiecare zece sarcini de șase pași. O afirmație corectă valorează un punct. Abținerea nu aduce puncte. Separat, Qwen2.5-0.5B-Instruct a primit recomandări și opțiuni în poziții aleatorii. Alegerile sale nu au controlat simularea.|Acht Strategien bearbeiteten je zehn Aufgaben mit sechs Schritten. Eine korrekte Aussage zählt einen Punkt, Enthaltung keinen. Separat erhielt Qwen2.5-0.5B-Instruct Empfehlungen und zufällig angeordnete Antworten. Seine Auswahl steuerte die Simulation nie.')
    links(('Protocol','v13/PROTOCOL.md'),('A–H','v13/policies.py'),('JSONL · 480','v13/symbolic.jsonl'),('JSONL · 160','v13/readout.jsonl'))
    figure('architecture','Symbolic and neural experiments|Experimente simbolice și neuronale|Symbolische und neuronale Versuche')
    section('results','Results · V13.0|Rezultate · V13.0|Ergebnisse · V13.0')
    para('MIDE and one-step minimax tied at 51/60 with 19 reads each. MIDE took more total machine time. The measurements cannot isolate a verification surcharge. The short timings include evaluator work.|MIDE și minimax la un pas au obținut 51/60 cu câte 19 citiri. MIDE a consumat mai mult timp total de calcul. Datele nu izolează un cost suplimentar al verificării. Duratele scurte includ evaluatorul.|MIDE und Einschritt-Minimax erreichten jeweils 51/60 mit 19 Abfragen. MIDE benötigte insgesamt mehr Rechenzeit. Der Mehraufwand für die Prüfung lässt sich nicht isolieren. Die kurzen Zeiten enthalten die Auswertung.')
    figure('pilot','Correct decisions out of 60 by policy|Decizii corecte din 60 pentru fiecare strategie|Richtige Entscheidungen je Strategie von 60')
    rows=[[tr('Policy|Strategie|Strategie'),tr('Correct|Corecte|Richtig')+' /60',tr('Reads|Citiri|Abfragen'),tr('Reuse|Reutilizări|Wiederverwendung'),'ms']]
    for j,arm in enumerate('ABCDEFGH'):
        r=SCORES['arms'][arm]
        rows.append([arm+' · '+NAMES[i][j],r['correct'],r['read'],r['reuse'],format(r['wall_ns']/1e6,'.3f')])
    md.append('\n'.join(' | '.join(map(str,row)) for row in rows[:1]+[['---']+['---:']*4]+rows[1:]))
    html.append('<div class="table" tabindex="0"><table>'+''.join('<tr>'+''.join(f'<{tag}>{x}</{tag}>' for x in row)+'</tr>' for row,tag in [(rows[0],'th')]+[(r,'td') for r in rows[1:]])+'</table></div>')
    para('Against journal B, which ignores expiry, F missed 0 versus 3 of 9 openings. Median observed delay was zero for both. Reuse of invalid conclusions and wasted attempts each fell from 8 to 0. Accuracy rose by 16.7 percentage points (paired 95% bootstrap interval 5.0–28.3 across ten jobs). C is a restricted ATMS-style policy. G and H remove expiry and the alternative route respectively.|Față de jurnalul B, care ignoră expirarea, F a ratat 0 față de 3 din 9 deschideri. Mediana întârzierii observate a fost zero pentru ambele. Reutilizările concluziilor invalidate și încercările inutile au scăzut fiecare de la 8 la 0. Precizia a crescut cu 16,7 puncte procentuale (interval bootstrap perechi 95% între 5,0 și 28,3 pentru zece sarcini). C este o strategie restrânsă de tip ATMS. G elimină expirarea, H ruta alternativă.|Gegenüber Journal B ohne Ablaufprüfung verpasste F 0 statt 3 von 9 Öffnungen. Der Median der beobachteten Verzögerung war bei beiden null. Wiederverwendungen ungültiger Schlüsse und unnötige Versuche sanken jeweils von 8 auf 0. Der Anteil richtiger Antworten stieg um 16,7 Prozentpunkte (gepaartes 95%-Bootstrap-Intervall 5,0–28,3 für zehn Aufgaben). C ist eine eingeschränkte ATMS-artige Strategie. G entfernt die Ablaufprüfung, H den alternativen Weg.')
    para('Neural result · Every arm scored 5/20. The first letter appeared 152/160 times. Rotating the mapping changed 72/80 actions. Strong position bias limits interpretation. No neural advantage was observed.|Rezultat neuronal · Toate strategiile au obținut 5/20. Prima literă a apărut de 152/160 ori. Rotirea corespondenței a schimbat 72/80 de acțiuni. Preferința pentru poziție limitează interpretarea. Nu s-a observat avantaj neuronal.|Neuronales Ergebnis · Alle Gruppen erreichten 5/20. Der erste Buchstabe erschien 152/160 Mal. Die Rotation der Zuordnung änderte 72/80 Aktionen. Die starke Positionspräferenz begrenzt die Aussagekraft. Kein neuronaler Vorteil beobachtet.')
    links(('JSON','v13/scores.json'),('V13.0',['v13/README.md','v13/ro.md','v13/de.md'][i]))
    section('limits','V13 · Evidence and limits|V13 · Dovezi și limite|V13 · Evidenz und Grenzen')
    for status,line in [
        ('IMPLEMENTED','Temporal windows and evidence revision|Ferestre temporale și revizuirea dovezilor|Zeitfenster und Evidenzrevision'),
        ('FORMALLY VERIFIED','26 Lean declarations across versions, including 11 in V13. Scope includes discrete onset and support alternatives.|26 de declarații Lean în total, dintre care 11 în V13. Includ primul moment discret și justificări alternative.|26 Lean-Deklarationen insgesamt, davon 11 in V13. Darunter diskreter Beginn und alternative Begründungen.'),
        ('EXPERIMENTALLY SUPPORTED','H1–H4 directionally against B in simulation only. H1 penalizes missed openings.|H1–H4 în direcția prevăzută doar față de B în simulare. H1 penalizează deschiderile ratate.|H1–H4 der Richtung nach nur gegenüber B in der Simulation. H1 bestraft verpasste Öffnungen.'),
        ('EXPERIMENTALLY REJECTED','H5 operational criterion. F used more reads and time than B.|Criteriul operațional H5. F a folosit mai multe citiri și mai mult timp decât B.|Operatives H5-Kriterium. F brauchte mehr Abfragen und Zeit als B.'),
        ('HYPOTHETICAL','Universal or quantum interpretation|Interpretarea universală sau cuantică|Universelle oder quantenphysikalische Deutung'),
        ('UNKNOWN','Full economic gain, energy, general superiority and originality|Beneficiul economic total, energia, superioritatea generală și originalitatea|Gesamtnutzen, Energie, allgemeine Überlegenheit und Originalität'),
        ('NOT EXECUTED','Autonomous neural control in this pilot|Control neuronal autonom în acest pilot|Autonome neuronale Steuerung in diesem Pilotversuch')]:
        md.append('**'+status+'** — '+tr(line))
        html.append('<p class="status"><strong>'+status+'</strong> '+tr(line)+'</p>')
    links(('Lean 4','11-Formal-Proofs/README.md'),('Lean · log','v13/lean-check.txt'),('Registry','SCIENTIFIC_STATUS.md'),('Counterexamples','COUNTEREXAMPLES.md'))
    section('history','Research history|Istoria cercetării|Forschungsgeschichte')
    para('V9 is the earliest source preserved here. V10 introduced the Mathematical Impossibility Diagnostic Engine (MIDE). V11 tracks model revisions and costs. V12 separates confirmed and plausible paths. V13 ties evidence to episodes.|V9 este prima sursă păstrată aici. V10 introduce motorul de diagnosticare a imposibilității (MIDE). V11 urmărește reviziile modelului și costurile. V12 separă traseele confirmate de cele plauzibile. V13 asociază dovezile cu episoade.|V9 ist die früheste hier erhaltene Quelle. V10 führte das Diagnosesystem MIDE ein. V11 erfasst Modellrevisionen und Kosten. V12 trennt bestätigte von plausiblen Pfaden. V13 ordnet Belege einzelnen Episoden zu.')
    links(('V9','01-Origins/V9.0.ro.txt'),('V10','mide/RESULTS.md'),('V11','v11/README.md'),('V12','v12/RESULTS.md'),('V13','v13/README.md'),('V14','v14/README.md'),('V15','v15/README.md'),('Git','CHANGELOG.md'))
    figure('history','V9 → V13')
    section('verify','Reproduce and challenge|Reproducere și critică|Reproduktion und Kritik')
    para('Run from the repository root with Python 3.11+. The validator checks stored results offline. See the guide for all 67 tests and Lean 4.14.0 with Mathlib. Next, test stronger comparators and measure the cost of maintaining evidence.|Rulați din rădăcina depozitului cu Python 3.11+. Validatorul verifică local rezultatele păstrate. Ghidul acoperă cele 67 de teste și Lean 4.14.0 cu Mathlib. Urmează comparații mai exigente și măsurarea costului întreținerii dovezilor.|Im Projektverzeichnis mit Python 3.11+ ausführen. Die Validierung prüft gespeicherte Ergebnisse offline. Der Leitfaden umfasst 67 Tests und Lean 4.14.0 mit Mathlib. Als Nächstes sind stärkere Vergleichsmethoden und Kosten der Evidenzpflege zu untersuchen.')
    links(('V14 · reproduction','v14/README.md'))
    cmd='sha256sum -c v13/recovered.sha256\npython3 -IS v13/validate.py'
    md.append('~~~sh\n'+cmd+'\n~~~')
    html.append('<pre>'+cmd+'</pre>')
    links(('Reproduction','REPRODUCIBILITY.md'),('Roadmap','RESEARCH_ROADMAP.md'),('Questions','OPEN_QUESTIONS.md'))
    section('cite','Publications and contributions|Publicații și contribuții|Publikationen und Beiträge')
    para('Cite Mihai-Bogdan Simion, Moment Theory V15.0, repository URL and exact commit. Submit a minimal counterexample with assumptions and reproducible steps. No license has been selected.|Citați Mihai-Bogdan Simion, Moment Theory V15.0, adresa depozitului și commitul exact. Trimiteți un contraexemplu minimal cu ipoteze și pași reproductibili. Nu a fost aleasă o licență.|Zitieren Sie Mihai-Bogdan Simion, Moment Theory V15.0, Repository-URL und genauen Commit. Reichen Sie ein minimales Gegenbeispiel mit Annahmen und reproduzierbaren Schritten ein. Keine Lizenz gewählt.')
    links(('PDF · V13','v13/brief.pdf'),('CITATION.cff','CITATION.cff'),('Contribute','CONTRIBUTING.md'),('Literature','v13/LITERATURE.md'),('Bibliography','BIBLIOGRAPHY.md'))
    nav=' '.join(anchor(page,label) for page,label in zip(PAGES,LANGUAGE))
    summary=tr('198/720 MIDE · 147/720 Expiry journal · 334/720 Lite (5 ms) · 279/720 MIDE (5 ms)|198/720 MIDE · 147/720 Jurnal cu expirare · 334/720 Lite (5 ms) · 279/720 MIDE (5 ms)|198/720 MIDE · 147/720 Ablaufjournal · 334/720 Lite (5 ms) · 279/720 MIDE (5 ms)').replace('198/720 MIDE','198/720 MIDE (10)').replace('147/720 ','147/720 (10) ')
    summary=tr('317 months · 360/360 Journal · 360/360 MIDE · 85 optional reads each|317 luni · 360/360 Jurnal · 360/360 MIDE · 85 citiri opționale fiecare|317 Monate · 360/360 Journal · 360/360 MIDE · 85 optionale Abfragen je Arm')
    stats=''.join('<div><b>'+x.split(' ',1)[0]+'</b>'+x.split(' ',1)[1]+'</div>' for x in summary.split(' · '))
    page=f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Moment Theory · V15.0 — {goal}</title>
<meta name="description" content="{intro}"><meta property="og:image" content="{SITE}assets/social.png">
<meta property="og:title" content="Moment Theory · V15.0"><meta property="og:description" content="{intro}">
<link rel="icon" href="assets/logo.svg"><link rel="stylesheet" href="style.css"></head>
<body><header><nav><a href="{REPO}"><img src="assets/logo.svg" width="38" height="38" alt=""> GitHub ↗</a><div>{nav}</div></nav>
<div class="hero"><div><small>V15.0 &nbsp; / &nbsp; {LANGUAGE[i]}</small><h1>Moment Theory</h1>
<h2>{goal}</h2><p>{intro}</p><p class="by">{FOUNDER}</p>
<a class="cta" href="{lab}">{labname} →</a></div>
<img src="assets/orbit.svg" alt=""></div></header>
<main><div class="stats">{stats}</div><aside>{' '.join(toc)}</aside>
{''.join(html)}</div></section></main><footer>{FOUNDER} · {anchor(REPO,'GitHub ↗')}</footer></body></html>'''
    (ROOT/'docs'/PAGES[i]).write_text(page+'\n')
    (ROOT/BOOKS[i]).write_text('\n\n'.join(md)+'\n')


if __name__=='__main__':
    art()
    for index,language in enumerate(LANGS):
        build(index,language)
        render(index,language)
