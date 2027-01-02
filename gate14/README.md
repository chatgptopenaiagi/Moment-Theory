# V14 · Raport de trecere / Validation gate / Validierungsprüfung
Mihai-Bogdan Simion — Founder and Concept Originator. Codex, audit retrospectiv, 2027-01-02. Baza a94543e. [Protocol](../v14/PROTOCOL.md) · [Comparație completă](results.csv) · [Jurnale](../v14/jobs.jsonl)

**Decizie** — V14 permite un comparator minimal. Costul complexității MIDE nu este justificat în general. Nicio autorizare a extinderii integrale.  
**English** — Reproducible V14 analysis. Matched journal B trails H on hits. Lite beats H under the time cap. Only a minimal comparison is warranted.  
**Deutsch** — Die V14-Auswertung ist reproduzierbar. Bei gleicher Abfragezahl liegt B hinter H. Unter dem Zeitlimit schlägt Lite H. Nur ein kleiner Vergleich ist gerechtfertigt.

1. Finalizare. Cele 2970 de combinații și cele 36 de răspunsuri sunt arhivate. J este adevărul de referință, exclus din clasament.
2. Reproducere. Git local și remote au coincis. Verificările de integritate, analiza V14, protocolul din 907b103, cele 11 teste și jurnalul Lean au trecut. Analiza a reprodus sumarul octet cu octet. Nu s-au refăcut inferențele sau măsurătorile fizice. Timpii provin din înregistrarea originală.
3. Adversar. O reconstrucție independentă a jurnalului B prin punct fix pe ultimele surse, retrageri, expirări și părinți a reprodus toate cele 720 de decizii și toate alegerile de citire în regimul impus. B respectă specificația limitată. Alege primul bit necunoscut chiar dacă este irelevant. C controlează selecția adaptivă.
4. Bugete. Aceleași 30 de seed-uri, memorie inițială goală, 24 de pași, aceeași succesiune publică și aceleași prețuri. Fiecare strategie citește exact o dată la primii zece pași, inclusiv citirea de umplere când verdictul este decis. Valoarea observată depinde de bitul ales. Cele 300 de citiri nu garantează aceeași informație dobândită. Regimurile de timp și cost sunt separate. Nu există o rulare care impune simultan consum identic, durată identică și cost final identic.
5. Rezultate la consum impus. H are 198 corecte și 3 erori față de 147 și 12 pentru B. C are 194 și 12. E și Lite au fiecare 194 și 3. A are 436 și 221. H economisește 87 unități sintetice față de B și 4 față de Lite, fără preț pentru implementare. La 60 de unități pe sarcină B/H/I obțin 164/258/254. La 5 ms obțin 213/279/334. H nu domină.
6. Complexitate. În regimul impus, medianele timpului pe sarcină sunt 0,437/2,821/0,560 ms pentru B/H/I. Totalul B este sensibil la valori extreme. Coloana lines numără liniile distincte din policy.py executate la actualizare, alegere și proiecție pe CPython 3.14.10. Indicator de suprafață executată, fără echivalare cu efortul uman. H examinează lumi booleene (2^d la d biți) și produse de blocaje. B și I verifică direct rutele. În forma actuală H aduce patru reușite peste Lite în 720 de pași la aproximativ cinci ori mediana. Preferăm comparatorul simplu pentru MICRO.

**Corecție de interpretare.** carry din protocol indică repetarea unui verdict anterior corect devenit greșit după schimbarea adevărului. Nu dovedește expirarea. Analiza suplimentară expiry_sensitive numără afirmațiile care se schimbă ori dispar dacă reactivăm expirarea pe aceeași istorie și exact aceleași citiri. A are 503, G are 367. Celelalte aplică deja expirarea și au zero prin construcție. Nu putem identifica intenția agentului sau numărul tuturor dovezilor vechi redundante. Rezultatul este retrospectiv și nu înlocuiește H14.1.

~~~bash
set -eo pipefail
sha256sum -c v14/protocol.sha256
sha256sum -c v14/results.sha256
python3 -m v14.analyze | diff -u v14/summary.json -
python3 -m gate14.check | diff -u gate14/results.csv -
~~~
