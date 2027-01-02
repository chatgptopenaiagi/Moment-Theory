![Moment Theory](docs/assets/banner.svg)

# MOMENT THEORY · V15.0

Founder and Concept Originator — Mihai-Bogdan Simion

**Când devine accesibil un obiectiv, pentru cine și când apar dovezile?**

Studiem cum timpul, resursele și cunoașterea deschid sau închid căile către un obiectiv. MIDE este laboratorul experimental al Teoriei Momentului.

[English](README.md) · [Română](README.ro.md) · [Deutsch](README.de.md) · [Site](https://chatgptopenaiagi.github.io/Moment-Theory/ro.html) · [PDF](v14/brief.pdf) · [V14.0](v14/README.md)

## V15 · Accesibilitate economică

Un jurnal simplu cu expirare a egalat MIDE în toate cele 360 de decizii și a folosit aceleași 85 de citiri opționale. Jurnalul a fost mai rapid la informație egală. Explorați local traiectorii ipotetice, lichiditate și incertitudine. Fără recomandări financiare.

Studiu cu informații incomplete. MIDE și programarea dinamică au certificat fiecare 1496 din 1824 de cazuri cu 1386 de citiri. Deschideți docs/lab/index.html în copia descărcată.

[Laborator economic](docs/lab/index.html) · [V15 · 1824](v15/frontier/README.md) · [V15 · PDF](v15/brief.pdf) · [V15](v15/ro.md) · [MICRO · NO-GO](micro/README.md) · [V14 · Audit](gate14/README.md)

## V14 · Ce buget contează?

Cu exact zece citiri pe sarcină, MIDE a obținut 198/720 față de 147/720 pentru jurnalul cu expirare. La 5 ms pe sarcină, Lite a depășit MIDE cu 334 față de 279. MIDE a lăsat 212 pași neexecutați. Clasamentul depinde de constrângere.

Critica lui Claude privind V13 a motivat controlul consumului. Vechiul jurnal a folosit 3 citiri, MIDE 19. V14 testează 30 de sarcini noi în 11 regimuri. J este referința evaluatorului. Graficul compară afirmațiile corecte, cu zero puncte pentru erori și abțineri.

[V14 · PDF](v14/brief.pdf) · [H14.1–6](v14/PROTOCOL.md) · [A–J](v14/METHOD.md) · [V13 → V14](v14/RECOVERY.md)

![Afirmații corecte / 720 · A–I · 10 / 5 ms](docs/assets/budget-ro.svg)

## Ce a rezistat verificării?

Diferențe medii pe sarcină cu intervale descriptive bootstrap perechi de 95%. H14.1 expirarea a evitat 4,23 [3,90, 4,53] reutilizări greșite. H14.2 MIDE a câștigat 1,70 [1,33, 2,07] afirmații corecte față de B. H14.3 față de C în șase cazuri conflictuale rămâne neconcludentă, 0 [−0,50, 0,50]. H14.4 separă patru situații epistemice prin construcție.

H14.5 Qwen3-4B a obținut 11/18 cu recomandări corecte și 8/18 fără ele. Ambele variante au fost stabile în 5/6 triplete. Doar trei cazuri semantice, alt model decât în V13 și niciun alt consilier. H14.6 a economisit 2,40 [1,67, 3,07] unități sintetice pe sarcină. Economia de muncă umană rămâne necunoscută.

La plafonul de zece, A a obținut 424 corecte cu 256 de erori. H a obținut 221 cu patru erori. Numărarea exclusivă a reușitelor poate favoriza presupunerile expirate. Superioritatea generală rămâne nedemonstrată. Mai jos sunt limitele formale, cele opt verificări Lean și contraexemplele.

[Results](v14/RESULTS.md) · [JSON](v14/summary.json) · [JSONL · 2970](v14/jobs.jsonl) · [JSONL · 36](v14/neural.jsonl) · [F · A · K](v14/MATH.md) · [Lean](v14/Windows.lean) · [Reproduction](v14/README.md) · [Literature](v14/PRIOR.md) · [License options](v14/LICENSING.md)

## Origini

> “Impossibility is a mathematical moment, bordered by space and time, inside the macro, micro and quantum realms.”

Ipoteza filosofică a fondatorului inspiră o întrebare testabilă. Oportunitatea apare odată cu descoperirea ei? La 40 km/h, un vehicul parcurge 8 km în 12 minute. Pentru 10 km sunt necesare 15 minute la aceeași viteză, presupunând că autonomia este independentă de viteză.

[V9.0 · Mihai-Bogdan Simion](01-Origins/V9.0.ro.txt) · [Founder · Fondator · Gründer](AUTHORS.md)

## Matematica accesului și a pierderii

Pentru obiectivul E și observatorul O, fereastra cuprinde momentele în care O poate realiza E. Frontiera ei delimitează accesul în timp. Pragul este infimul.

$$W_A(E,O)=\{t\ge t_0:A(E,O,t)=1\},\qquad t^*=\inf W_A(E,O)$$

Pentru (2, 5] pragul 2 nu este atins. Un moment izolat poate fi accesibil cu durată zero. În exemplul discret, dovada primită la 5 privește primul episod ratat. A doua deschidere, la 5, este confirmată la 6.

[F15–17](MATHEMATICAL_FOUNDATIONS.md) · [Python](06-Time-and-Space/onset.py) · [JSON](06-Time-and-Space/examples.json)

![Acces, pierdere și confirmare întârziată](docs/assets/windows-ro.svg)

## Observator și model

Realizabilitatea F, accesibilitatea A și utilitatea U au dovezi distincte. În modelul de referință există un drum prin x, dar observatorului îi lipsește ultima tranziție. Într-un graf fix, un drum dovedește accesul. O mulțime închisă la tranziții care conține startul și exclude toate țintele dovedește inaccesibilitatea în model.

![O se oprește la x, L permite E](docs/assets/frontier-ro.svg)

## Revizuirea cunoașterii

Separăm realizabilitatea tᵣ, accesul tₐ și confirmarea curentă tₖ. Măsurăm tₖ − tₐ doar în același episod. La pasul 2 rămâne o justificare alternativă. La 3 expiră. Verdictul devine STALE fără a dovedi o schimbare fizică.

[Python](v13/revision.py) · [JSON](v13/examples.json)

![Justificări valide pe pas, 0 → 2 → 1 → 0](docs/assets/revision-ro.svg)

## V13 · Laborator experimental

**V13 · 67/67 teste · 26 declarații Lean · 480 de decizii simbolice · 160 de răspunsuri neuronale**

Opt strategii au parcurs fiecare zece sarcini de șase pași. O afirmație corectă valorează un punct. Abținerea nu aduce puncte. Separat, Qwen2.5-0.5B-Instruct a primit recomandări și opțiuni în poziții aleatorii. Alegerile sale nu au controlat simularea.

[Protocol](v13/PROTOCOL.md) · [A–H](v13/policies.py) · [JSONL · 480](v13/symbolic.jsonl) · [JSONL · 160](v13/readout.jsonl)

![Experimente simbolice și neuronale](docs/assets/architecture-ro.svg)

## Rezultate · V13.0

MIDE și minimax la un pas au obținut 51/60 cu câte 19 citiri. MIDE a consumat mai mult timp total de calcul. Datele nu izolează un cost suplimentar al verificării. Duratele scurte includ evaluatorul.

![Decizii corecte din 60 pentru fiecare strategie](docs/assets/pilot-ro.svg)

Strategie | Corecte /60 | Citiri | Reutilizări | ms
--- | ---: | ---: | ---: | ---:
A · Doar prezent | 12 | 19 | 0 | 1.342
B · Jurnal | 41 | 3 | 8 | 1.092
C · Tip ATMS | 50 | 19 | 0 | 1.440
D · Secvențial | 50 | 19 | 0 | 1.687
E · Minimax | 51 | 19 | 0 | 1.810
F · MIDE | 51 | 19 | 0 | 2.847
G · Fără expirare | 41 | 3 | 8 | 2.394
H · Fără alternativă | 45 | 19 | 0 | 2.688

Față de jurnalul B, care ignoră expirarea, F a ratat 0 față de 3 din 9 deschideri. Mediana întârzierii observate a fost zero pentru ambele. Reutilizările concluziilor invalidate și încercările inutile au scăzut fiecare de la 8 la 0. Precizia a crescut cu 16,7 puncte procentuale (interval bootstrap perechi 95% între 5,0 și 28,3 pentru zece sarcini). C este o strategie restrânsă de tip ATMS. G elimină expirarea, H ruta alternativă.

Rezultat neuronal · Toate strategiile au obținut 5/20. Prima literă a apărut de 152/160 ori. Rotirea corespondenței a schimbat 72/80 de acțiuni. Preferința pentru poziție limitează interpretarea. Nu s-a observat avantaj neuronal.

[JSON](v13/scores.json) · [V13.0](v13/ro.md)

## V13 · Dovezi și limite

**IMPLEMENTED** — Ferestre temporale și revizuirea dovezilor

**FORMALLY VERIFIED** — 26 de declarații Lean în total, dintre care 11 în V13. Includ primul moment discret și justificări alternative.

**EXPERIMENTALLY SUPPORTED** — H1–H4 în direcția prevăzută doar față de B în simulare. H1 penalizează deschiderile ratate.

**EXPERIMENTALLY REJECTED** — Criteriul operațional H5. F a folosit mai multe citiri și mai mult timp decât B.

**HYPOTHETICAL** — Interpretarea universală sau cuantică

**UNKNOWN** — Beneficiul economic total, energia, superioritatea generală și originalitatea

**NOT EXECUTED** — Control neuronal autonom în acest pilot

[Lean 4](11-Formal-Proofs/README.md) · [Lean · log](v13/lean-check.txt) · [Registry](SCIENTIFIC_STATUS.md) · [Counterexamples](COUNTEREXAMPLES.md)

## Istoria cercetării

V9 este prima sursă păstrată aici. V10 introduce motorul de diagnosticare a imposibilității (MIDE). V11 urmărește reviziile modelului și costurile. V12 separă traseele confirmate de cele plauzibile. V13 asociază dovezile cu episoade.

[V9](01-Origins/V9.0.ro.txt) · [V10](mide/RESULTS.md) · [V11](v11/README.md) · [V12](v12/RESULTS.md) · [V13](v13/README.md) · [V14](v14/README.md) · [V15](v15/README.md) · [Git](CHANGELOG.md)

![V9 → V13](docs/assets/history-ro.svg)

## Reproducere și critică

Rulați din rădăcina depozitului cu Python 3.11+. Validatorul verifică local rezultatele păstrate. Ghidul acoperă cele 67 de teste și Lean 4.14.0 cu Mathlib. Urmează comparații mai exigente și măsurarea costului întreținerii dovezilor.

[V14 · reproduction](v14/README.md)

~~~sh
sha256sum -c v13/recovered.sha256
python3 -IS v13/validate.py
~~~

[Reproduction](REPRODUCIBILITY.md) · [Roadmap](RESEARCH_ROADMAP.md) · [Questions](OPEN_QUESTIONS.md)

## Publicații și contribuții

Citați Mihai-Bogdan Simion, Moment Theory V15.0, adresa depozitului și commitul exact. Trimiteți un contraexemplu minimal cu ipoteze și pași reproductibili. Nu a fost aleasă o licență.

[PDF · V13](v13/brief.pdf) · [CITATION.cff](CITATION.cff) · [Contribute](CONTRIBUTING.md) · [Literature](v13/LITERATURE.md) · [Bibliography](BIBLIOGRAPHY.md)
