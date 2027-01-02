# Moment Theory V15.0-MICRO · Economic Transformation Experiment

Mihai-Bogdan Simion — Founder and Concept Originator. Codex, implementare și verificare. Simulare sintetică, 2 ianuarie 2027.

**NO-GO** pentru extinderea motorului economic. Același rezultat în toate cele 12 cazuri, inclusiv la expirare. Niciun avantaj decizional măsurat. Păstrăm calculatorul și comparația.
**English** — Both methods matched the discounted evaluator in all 12 synthetic cases. Faster arithmetic alone did not meet the preregistered criterion. No expansion.
**Deutsch** — Beide Verfahren stimmten in allen zwölf synthetischen Fällen mit der Barwertprüfung überein. Schnellere Berechnung allein erfüllte das vorab festgelegte Kriterium nicht. Kein Ausbau.

[Raport V14](../gate14/README.md) · [Specificație, strategie V15 amânată și reguli](PROTOCOL.md) · [Calculator și comparator](calc.py) · [Evaluare](run.py) · [Date brute](raw.json) · [Teste](test_micro.py)

## 1. Timpul până la primul sold eligibil

Convenții în [protocolul local](PROTOCOL.md), commit a795484, anterior implementării 39bb978 și datelor a9ffe56. Capital 10.000 EUR, 1.500 EUR lunar la sfârșit de lună, 5% anual efectiv ipotetic, fără taxe sau comisioane. Soluția geometrică și registrul nominal lunar coincid. Calcul cu 48 de cifre semnificative, comparație înainte de afișarea la cent. Lunile sunt întregi. În ultima linie soldurile sunt exprimate în puterea de cumpărare inițială.

|Scenariu|Luna anterioară, EUR|Prima atingere, EUR|Luni|Durată|Diferență față de durata raportată|
|---|---:|---:|---:|---|---:|
|Bază|998.545,23|1.004.113,43|317|26 ani 5 luni|0|
|2.000 EUR lunar imediat|998.394,19|1.004.461,77|269|22 ani 5 luni|0|
|7% ipotetic|996.328,36|1.003.461,75|271|22 ani 7 luni|0|
|Inflație 2%, țintă reală, depuneri indexate|996.494,29|1.000.404,36|391|32 ani 7 luni|0|

**Sensibilitate.** Plus 500 EUR economisiți lunar de la început reduc durata cu 48 de luni. Plus două puncte procentuale de randament ipotetic o reduc cu 46. Diferența este două luni. Posibilitatea de a economisi depinde de venit și cheltuieli. Piața și inflația sunt externe. Niciun randament nu este promis.

|Variație izolată|Luni|Interpretare|
|---|---:|---|
|Capital 20.000 EUR|310|7 luni economisite|
|Randament zero|660|55 ani prin simplă adunare|
|Inflație 2%, țintă reală, contribuție nominală fixă|468|77 luni peste scenariul indexat|
|Taxă sintetică 20% pe câștigul lunar pozitiv|349|32 luni suplimentare|
|Comision anual efectiv 1% din sold|350|33 luni suplimentare|

La 20, 25 și 30 de ani, soldul de bază este 635.239,71, 912.465,33 și respectiv 1.266.283,28 EUR. Pragul este depășit numai la ultimul dintre aceste trei orizonturi. Impozitul și comisionul sunt convenții de model, fără legătură cu un regim fiscal anume. Pentru ținta reală indexăm și prima depunere cu o lună de inflație. Nu folosim diferența simplă 5% minus 2%.

## 2. O singură competență

Ipotezele sunt sintetice. Bugetul este de 120 de ore. Venitul net inițial de 3.000 EUR include o capacitate de economisire de 1.500 EUR. Formarea costă 2.400 EUR în numerar plus 1.800 EUR timp evaluat separat. Succesul monetizării, presupus cu probabilitatea 0,65, aduce 600 EUR lunar în plus și presupune 100 EUR lunar costuri recurente. Pentru lunile 9–128 se economisesc 2.000 EUR, apoi din nou 1.500 EUR. Eșecul cu probabilitatea 0,35 păstrează economiile de bază după plata formării. Competența este dobândită în ambele ramuri. Incertitudinea privește exclusiv venitul.

|Moment, în luni de la originea comună|Succes|Eșec|
|---|---:|---:|
|Oportunitate|0|0|
|Acces și plată|1|1|
|Competență|7|7|
|Primul venit suplimentar|9|absent|
|Recuperarea diferenței de sold față de bază|13|absentă|
|Recuperare incluzând timpul|17|absentă|
|Ținta nominală|290|318|

În scenariul favorabil, câștigul față de bază este de 27 de luni, sub cele 48 de luni obținute prin economisire imediată permanentă. În scenariul nefavorabil, obiectivul întârzie o lună. Costul uman nu este retras din cont. În ramura de eșec diferența de capital rămâne negativă întrucât depunerile ulterioare sunt identice. t_A=1 și t_M=9 descriu un exemplu, fără a impune universal momente diferite.

## 3. Decizii și costuri

Un tabel cu solduri lunare, proiecția prin ferestre finite și evaluatorul cu fluxuri actualizate folosesc aceeași fișă. Diferența economică este valoarea terminală incrementală așteptată după includerea timpului, la orizontul cazului. Nu este valoarea actuală, venitul sigur sau un beneficiu produs de software. Regula este neutră la risc. La expirare, decizia se amână fără imputarea unei valori nule.

|Caz|Diferență EUR|Decizie comună|
|---|---:|---|
|Bază|110.772,20|Formare|
|Eșec sigur|−18.078,50|Păstrare|
|Succes sigur|180.153,35|Formare|
|Probabilitate 5%|−8.166,91|Păstrare|
|Cost inițial 9.000|82.363,13|Formare|
|Beneficiu șase luni|−10.035,51|Păstrare|
|Fără surplus|−18.078,50|Păstrare|
|Cost recurent 300|59.231,92|Formare|
|Pregătire 12 luni|107.666,91|Formare|
|Orizont 12 luni|−3.084,14|Păstrare|
|Dovadă expirată|necunoscută|Amânare|
|Dovadă reînnoită, p=10%|1.744,68|Formare|

Ambele au 12/12 decizii conforme la fiecare verificare, inclusiv șase alegeri de formare, cinci de păstrare și o amânare. Diferența absolută maximă față de evaluator a fost sub un cent. Cele trei formule sunt echivalente pe fluxurile date. Validarea internă este limitată la convențiile comune. Nu există observații de carieră, măsurare a salariilor sau control extern.

|Metodă|Mediană ms/lot|Q1–Q3 ms|Maxim ms|
|---|---:|---:|---:|
|Tabel lunar|11,674|10,776–14,076|35,988|
|Ferestre geometrice|2,255|2,211–2,982|8,194|

Cele 101 loturi pereche au respectat limita de o secundă fiecare. Această diferență reflectă desfășurarea a sute de luni față de evaluarea unei sume geometrice. Și un tabel convențional poate utiliza aceeași formulă. Nu există dovadă că timpul câștigat provine dintr-o proprietate specifică Moment Theory. Nu am măsurat costuri umane reale, energie sau beneficiu pe termen lung. H15.4 și H15.6 rămân netestate direct. Nu se implementează arhitectura V15 integrală.

## Reproducere

Din rădăcină, CPython 3.14.10, bibliotecă standard. Verificarea arhivei reface aritmetica. Pentru o rulare nouă, folosiți un fișier separat. Timpii variază.

~~~bash
set -eo pipefail
git show a795484:micro/PROTOCOL.md | cmp - micro/PROTOCOL.md
sha256sum -c micro/protocol.sha256
sha256sum -c micro/raw.sha256
python3 -m unittest micro.test_micro
python3 -m micro.run > "$(mktemp)"
~~~
