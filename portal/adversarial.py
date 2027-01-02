"""Comparison panels anchored in the signed-off V14 summary."""
import json
from figures import ROOT,panel,tx,svg,CYAN,LILAC

data=json.loads((ROOT/'v14/summary.json').read_text())
names=[
    'Journal|Jurnal|Journal','Expiry|Expirare|Ablauf','Adaptive|Adaptiv|Adaptiv',
    'Sequential|Secvențial|Sequenziell','ATMS-style|Tip ATMS|ATMS-artig',
    'Minimax','No expiry|Fără expirare|Ohne Ablauf','MIDE','Lite']


def add(lang,tr,section,para,links,figure):
    section('adversarial','V14 · Which budget matters?|V14 · Ce buget contează?|V14 · Welches Budget zählt?')
    para('With exactly ten reads per task, MIDE scored 198/720 against 147/720 for an expiry-aware journal. With 5 ms per task, Lite led MIDE 334 to 279. MIDE left 212 ticks unfinished. The ranking depends on the constraint.|Cu exact zece citiri pe sarcină, MIDE a obținut 198/720 față de 147/720 pentru jurnalul cu expirare. La 5 ms pe sarcină, Lite a depășit MIDE cu 334 față de 279. MIDE a lăsat 212 pași neexecutați. Clasamentul depinde de constrângere.|Bei genau zehn Abfragen pro Aufgabe erreichte MIDE 198/720 gegenüber 147/720 für das Journal mit Ablaufprüfung. Bei 5 ms je Aufgabe lag Lite mit 334 vor MIDE mit 279. MIDE ließ 212 Schritte offen. Die Rangfolge hängt vom Budget ab.')
    para('Claude’s critique of V13 prompted a matched-use control. The old journal used 3 reads against 19 for MIDE. V14 tests 30 new tasks in 11 regimes. J is the evaluator’s truth reference. The chart compares correct assertions, with errors and abstentions both scoring zero.|Critica lui Claude privind V13 a motivat controlul consumului. Vechiul jurnal a folosit 3 citiri, MIDE 19. V14 testează 30 de sarcini noi în 11 regimuri. J este referința evaluatorului. Graficul compară afirmațiile corecte, cu zero puncte pentru erori și abțineri.|Claudes Kritik an V13 führte zur Kontrolle gleicher Nutzung. Das frühere Journal nutzte 3 Abfragen, MIDE 19. V14 prüft 30 neue Aufgaben in 11 Varianten. J ist die Referenz der Auswertung. Das Diagramm zählt korrekte Aussagen. Fehler und Enthaltungen erhalten null Punkte.')
    links(('V14 · PDF','v14/brief.pdf'),('H14.1–6','v14/PROTOCOL.md'),('A–J','v14/METHOD.md'),('V13 → V14','v14/RECOVERY.md'))
    title=tr('Correct assertions / 720|Afirmații corecte / 720|Richtige Aussagen / 720')
    body=panel(552)+tx(22,36,title,23)
    body+=tx(22,72,tr('10 forced reads|10 citiri impuse|10 feste Abfragen'),18,CYAN)+tx(314,72,'5 ms',18,LILAC)
    for j,arm in enumerate('ABCDEFGHI'):
        y=107+j*51
        body+=tx(20,y+10,arm+'  '+tr(names[j]),18)
        for idx,mode in enumerate(('forced','time')):
            v=data['totals'][mode][arm]['correct']
            color=(CYAN,LILAC)[idx]
            h=y+idx*20
            body+=f'<rect x="210" y="{h-12}" width="{v/2}" height="14" fill="{color}"/>'
            body+=tx(580,h+1,v,17,color,'end')
    svg('budget-'+lang,600,552,title,body)
    figure('budget',title+' · A–I · 10 / 5 ms')
    section('contrasts','What survived the controls?|Ce a rezistat verificării?|Was hielt der Prüfung stand?')
    para('Mean differences per task with descriptive paired 95% bootstrap intervals. H14.1 expiry avoided 4.23 [3.90, 4.53] wrong carryovers. H14.2 MIDE gained 1.70 [1.33, 2.07] correct assertions over B. H14.3 against C on six conflict tasks was inconclusive, 0 [−0.50, 0.50]. H14.4 distinguishes four evidence states by construction.|Diferențe medii pe sarcină cu intervale descriptive bootstrap perechi de 95%. H14.1 expirarea a evitat 4,23 [3,90, 4,53] reutilizări greșite. H14.2 MIDE a câștigat 1,70 [1,33, 2,07] afirmații corecte față de B. H14.3 față de C în șase cazuri conflictuale rămâne neconcludentă, 0 [−0,50, 0,50]. H14.4 separă patru situații epistemice prin construcție.|Mittlere Differenzen pro Aufgabe mit deskriptiven gepaarten 95%-Bootstrap-Intervallen. H14.1 Ablaufprüfung vermied 4,23 [3,90, 4,53] falsche Übernahmen. H14.2 MIDE gewann 1,70 [1,33, 2,07] richtige Aussagen gegenüber B. H14.3 gegenüber C in sechs Konfliktfällen blieb unentschieden, 0 [−0,50, 0,50]. H14.4 trennt konstruktiv vier Evidenzfälle.')
    para('H14.5 Qwen3-4B scored 11/18 with correct advice and 8/18 unaided. Both were stable in 5/6 triples. Just three semantic cases, a different model from V13 and no competing adviser. H14.6 saved 2.40 [1.67, 3.07] synthetic units per task. Human savings remain unknown.|H14.5 Qwen3-4B a obținut 11/18 cu recomandări corecte și 8/18 fără ele. Ambele variante au fost stabile în 5/6 triplete. Doar trei cazuri semantice, alt model decât în V13 și niciun alt consilier. H14.6 a economisit 2,40 [1,67, 3,07] unități sintetice pe sarcină. Economia de muncă umană rămâne necunoscută.|H14.5 Qwen3-4B erreichte 11/18 mit korrektem Rat und 8/18 ohne Rat. Beide blieben bei 5/6 Tripeln stabil. Nur drei semantische Fälle, anderes Modell als V13 und kein zweiter Ratgeber. H14.6 sparte 2,40 [1,67, 3,07] synthetische Einheiten pro Aufgabe. Menschliche Zeitersparnis bleibt unbekannt.')
    para('At a cap of ten, A achieved 424 correct with 256 errors. H achieved 221 with four errors. Counting only hits can favor stale guesses. No general superiority follows. See the formal scope, eight Lean proof checks and counterexamples below.|La plafonul de zece, A a obținut 424 corecte cu 256 de erori. H a obținut 221 cu patru erori. Numărarea exclusivă a reușitelor poate favoriza presupunerile expirate. Superioritatea generală rămâne nedemonstrată. Mai jos sunt limitele formale, cele opt verificări Lean și contraexemplele.|Bei höchstens zehn Abfragen erreichte A 424 Treffer mit 256 Fehlern. H erreichte 221 mit vier Fehlern. Reine Trefferzahlen können veraltete Vermutungen begünstigen. Eine allgemeine Überlegenheit folgt daraus nicht. Unten stehen Formalisierung, acht Lean-Prüfungen und Gegenbeispiele.')
    links(('Results','v14/RESULTS.md'),('JSON','v14/summary.json'),('JSONL · 2970','v14/jobs.jsonl'),('JSONL · 36','v14/neural.jsonl'),('F · A · K','v14/MATH.md'),('Lean','v14/Windows.lean'),('Reproduction','v14/README.md'),('Literature','v14/PRIOR.md'),('License options','v14/LICENSING.md'))
