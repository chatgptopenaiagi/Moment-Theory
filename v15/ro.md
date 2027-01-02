# Laborator de accesibilitate economică · V15
Mihai-Bogdan Simion — Founder and Concept Originator

**Întrebare.** În ce condiții un observator poate depăși o țintă de avere netă în orizontul ales? Starea cuprinde lichiditate, venit net, resurse, competențe, ore, dovezi, active, datorii și restricții. Averea este suma activelor minus datorii. Cifra de afaceri, profitul, venitul brut și valoarea estimată a firmei nu devin automat bani personali.

**Calcul.** q=(1+R)^(1/12). Depuneri P la finalul lunii dau C(n)=C₀qⁿ+P(qⁿ−1)/(q−1), sau C₀+nP pentru q=1. Prag nominal sau în EUR de astăzi după deflatare. Exemplul 10.000 EUR, 1.500 lunar și 5% atinge milionul în luna 317. Lipsa lichidității oprește traseul. O rută poate fi permisă la tF, accesibilă la tA, confirmată la tK și fructificată la tM. O dovadă expirată cere o nouă evaluare.

**Metodă.** Cinci scenarii incluzând baza, apoi șocuri corelate sintetice. Frecvența atingerii înainte de oprire este condiționată de model. Intervalele Wilson de 95% reflectă doar eșantionarea. Graful păstrează cel mult două transformări succesive și compară compromisuri Pareto. Registrul conține ipoteze fără clienți sau cerere validați. Nicio tranzacție, recomandare sau predicție despre succesul personal. Rezultatul negativ MICRO rămâne valabil în testul inițial.

[Protocol](PROTOCOL.md) · [Experimente](TRIALS.md) · [Date și reproducere](README.md) · [Literatură](PRIOR.md)

## Constatări
La informație egală, toate strategiile au 360/360. Jurnalul B și MIDE H au folosit câte 85 de citiri opționale, cu mediane în controlul egal de 167,5 și 247,1 µs pe sarcină. H15.4 respinsă. H15.3 a redus repetările eronate cu 0,267 [0,133–0,433] pe sarcină. H15.6 a adus 2,4 [2–2,833] reușite peste indexul fix. B a egalat H. H15.1–2 sunt exemple sintetice, educația reușită atinge pragul la 290 de luni, dar profilul cu patru ore nu poate începe. H15.5 neconcludentă. Calculul, modelul și hibridul au 8/8, 4/8 și 8/8. Nu există participanți umani. În 360 luni au reușit 615/1000 simulări [58,45%–64,47%]. Modelul nu este calibrat. Pentru reproducere, rulați comenzile din README în rădăcina depozitului. Păstrați separat orice măsurătoare nouă.

## Ce schimbă a doua citire?
În [studiul separat](frontier/README.md), când permisiunea este confirmată, o pereche fixă decide cel mult 4 din 16 configurații. Alegând a doua condiție după răspunsul la prima, putem decide 8. Lean verifică ambele limite. În cele nouă grupuri, MIDE complet și programarea dinamică au certificat fiecare 1496 din 1824 de cazuri cu 1386 de citiri. Restul de 328 sunt abțineri. Nu am măsurat viteza aici. Verdictul MICRO rămâne NO-GO. [Reluare și verificări](RECOVERY.md).
