# Labor für wirtschaftliche Erreichbarkeit · V15
Mihai-Bogdan Simion — Founder and Concept Originator

**Frage.** Unter welchen Bedingungen kann ein Beobachter das Vermögensziel innerhalb der Frist erreichen? Der Zustand umfasst Liquidität, Nettoeinkommen, Ressourcen, Fähigkeiten, Zeit, Belege, Vermögenswerte, Schulden und Beschränkungen. Nettovermögen ist Vermögen abzüglich Schulden. Umsatz, Gewinn, Bruttoeinkommen und geschätzter Firmenwert sind nicht automatisch privates Geld.

**Berechnung.** q=(1+R)^(1/12). Einzahlungen P zum Monatsende ergeben C(n)=C₀qⁿ+P(qⁿ−1)/(q−1), bei q=1 gilt C₀+nP. Nominales Ziel oder heutige Kaufkraft nach Deflation. Das Beispiel mit 10.000 EUR, monatlich 1.500 und 5% erreicht die Million in Monat 317. Fehlende Liquidität beendet den Pfad. Eine Möglichkeit kann ab tF bestehen, ab tA zugänglich sein, bei tK bestätigt werden und bei tM zum Ziel führen. Abgelaufene Belege erfordern erneute Prüfung.

**Methode.** Fünf Szenarien einschließlich Basis und synthetische korrelierte Schocks. Die Trefferquote vor Abbruch gilt nur im Modell. Wilson-Intervalle von 95% erfassen nur Stichprobenunsicherheit. Der Graph vergleicht höchstens zwei aufeinanderfolgende Änderungen anhand von Pareto-Kriterien. Das Register enthält Annahmen ohne bestätigte Kunden oder Nachfrage. Keine Transaktion, Empfehlung oder Erfolgsprognose. Das negative MICRO-Ergebnis bleibt im ursprünglichen Test gültig.

[Protokoll](PROTOCOL.md) · [Versuche](TRIALS.md) · [Daten und Reproduktion](README.md) · [Literatur](PRIOR.md)

## Befunde
Bei identischer Information erreichten alle Verfahren 360/360. Journal B und MIDE H nutzten je 85 optionale Abfragen. Im gleichen Kontrollbudget betrugen die Mediane 167,5 und 247,1 µs je Aufgabe. H15.4 verworfen. H15.3 verringerte falsche Wiederholungen um 0,267 [0,133–0,433] je Aufgabe. H15.6 gewann 2,4 [2–2,833] Treffer gegenüber dem festen Index. B erreichte dasselbe wie H. H15.1–2 sind synthetische Beispiele. Erfolgreiche Ausbildung erreicht das Ziel in Monat 290, bei nur vier Stunden ist der Einstieg ausgeschlossen. H15.5 bleibt offen. Rechnung, Modell und Hybrid erreichten 8/8, 4/8 und 8/8. Keine menschlichen Teilnehmer. In 360 Monaten erreichten 615/1000 Simulationen das Ziel [58,45%–64,47%]. Keine Kalibrierung. Zur Reproduktion die README-Befehle im Projektverzeichnis ausführen. Neue Messungen separat speichern.

## Was bringt die zweite Abfrage?
In der [separaten Studie](frontier/README.md) entscheidet bei bekannter Zustimmung ein festes Paar höchstens 4 von 16 Fällen. Hängt die zweite Abfrage von der ersten Antwort ab, sind 8 möglich. Lean bestätigt beide Grenzen. Über neun Gruppen bestätigten MIDE und dynamische Programmierung jeweils 1496 von 1824 Fällen mit 1386 Abfragen. 328 Fälle blieben offen. Kein Laufzeitvergleich in dieser Studie. MICRO bleibt NO-GO. [Wiederaufnahme und Prüfung](RECOVERY.md).
