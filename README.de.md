![Moment Theory](docs/assets/banner.svg)

# MOMENT THEORY · V13.0

Founder and Concept Originator — Mihai-Bogdan Simion

**Wann wird ein Ziel für wen erreichbar und wann liegen die Belege dafür vor?**

Wir untersuchen, wie Zeit, Ressourcen und Wissen Wege zu einem Ziel öffnen oder schließen. MIDE ist das Versuchslabor der Moment Theory.

[English](README.md) · [Română](README.ro.md) · [Deutsch](README.de.md) · [Website](https://chatgptopenaiagi.github.io/Moment-Theory/de.html) · [PDF](v13/brief.pdf) · [V13.0](v13/README.md)

**67/67 Tests · 26 Lean-Deklarationen · 480 symbolische Entscheidungen · 160 neuronale Antworten**

## Ursprung

> “Impossibility is a mathematical moment, bordered by space and time, inside the macro, micro and quantum realms.”

Die philosophische Hypothese des Gründers führt zu einer prüfbaren Frage. Fällt eine Gelegenheit mit ihrer Entdeckung zusammen? Bei 40 km/h fährt ein Fahrzeug in 12 Minuten 8 km. Für 10 km braucht es bei gleicher Geschwindigkeit 15 Minuten, sofern die Akkulaufzeit unabhängig ist.

[V9.0 · Mihai-Bogdan Simion](01-Origins/V9.0.ro.txt) · [Founder · Fondator · Gründer](AUTHORS.md)

## Mathematik der Erreichbarkeit und des Verlusts

Für Ziel E und Beobachter O umfasst das Zeitfenster alle Zeitpunkte, zu denen O das Ziel erreichen kann. Sein Rand bildet die zeitliche Grenze. Die Schwelle ist das Infimum.

$$W_A(E,O)=\{t\ge t_0:A(E,O,t)=1\},\qquad t^*=\inf W_A(E,O)$$

Für (2, 5] wird die Schwelle 2 nie angenommen. Ein einzelner zugänglicher Zeitpunkt hat Dauer null. Im diskreten Beispiel gehört der bei 5 erhaltene Beleg zur verpassten ersten Episode. Die zweite Öffnung bei 5 wird bei 6 bestätigt.

[F15–17](MATHEMATICAL_FOUNDATIONS.md) · [Python](06-Time-and-Space/onset.py) · [JSON](06-Time-and-Space/examples.json)

![Zugang, Verlust und verzögerte Bestätigung](docs/assets/windows-de.svg)

## Beobachter und Modell

Realisierbarkeit F, Erreichbarkeit A und Nutzen U haben eigene Belege. Im Referenzmodell gibt es einen Weg über x, doch dem Beobachter fehlt der letzte Übergang. Ein Pfad belegt Erreichbarkeit im festen Graphen. Eine unter Übergängen abgeschlossene Menge mit Start und ohne Ziel belegt Unerreichbarkeit im Modell.

![O endet bei x, L erlaubt E](docs/assets/frontier-de.svg)

## Wissensrevision

Wir trennen Realisierbarkeit tᵣ, Zugang tₐ und aktuelle Bestätigung tₖ. Wir messen tₖ − tₐ nur innerhalb einer Episode. Bei Schritt 2 bleibt eine alternative Begründung. Bei 3 verfällt sie. Das Urteil wird STALE, ohne eine physische Änderung zu belegen.

[Python](v13/revision.py) · [JSON](v13/examples.json)

![Gültige Begründungen je Schritt, 0 → 2 → 1 → 0](docs/assets/revision-de.svg)

## Versuchslabor

Acht Strategien bearbeiteten je zehn Aufgaben mit sechs Schritten. Eine korrekte Aussage zählt einen Punkt, Enthaltung keinen. Separat erhielt Qwen2.5-0.5B-Instruct Empfehlungen und zufällig angeordnete Antworten. Seine Auswahl steuerte die Simulation nie.

[Protocol](v13/PROTOCOL.md) · [A–H](v13/policies.py) · [JSONL · 480](v13/symbolic.jsonl) · [JSONL · 160](v13/readout.jsonl)

![Symbolische und neuronale Versuche](docs/assets/architecture-de.svg)

## Ergebnisse · V13.0

MIDE und Einschritt-Minimax erreichten jeweils 51/60 mit 19 Abfragen. MIDE benötigte insgesamt mehr Rechenzeit. Der Mehraufwand für die Prüfung lässt sich nicht isolieren. Die kurzen Zeiten enthalten die Auswertung.

![Richtige Entscheidungen je Strategie von 60](docs/assets/pilot-de.svg)

Strategie | Richtig /60 | Abfragen | Wiederverwendung | ms
--- | ---: | ---: | ---: | ---:
A · Nur aktuell | 12 | 19 | 0 | 1.342
B · Journal | 41 | 3 | 8 | 1.092
C · ATMS-artig | 50 | 19 | 0 | 1.440
D · Sequenziell | 50 | 19 | 0 | 1.687
E · Minimax | 51 | 19 | 0 | 1.810
F · MIDE | 51 | 19 | 0 | 2.847
G · Ohne Ablauf | 41 | 3 | 8 | 2.394
H · Ohne Alternative | 45 | 19 | 0 | 2.688

Gegenüber Journal B ohne Ablaufprüfung verpasste F 0 statt 3 von 9 Öffnungen. Der Median der beobachteten Verzögerung war bei beiden null. Wiederverwendungen ungültiger Schlüsse und unnötige Versuche sanken jeweils von 8 auf 0. Der Anteil richtiger Antworten stieg um 16,7 Prozentpunkte (gepaartes 95%-Bootstrap-Intervall 5,0–28,3 für zehn Aufgaben). C ist eine eingeschränkte ATMS-artige Strategie. G entfernt die Ablaufprüfung, H den alternativen Weg.

Neuronales Ergebnis · Alle Gruppen erreichten 5/20. Der erste Buchstabe erschien 152/160 Mal. Die Rotation der Zuordnung änderte 72/80 Aktionen. Die starke Positionspräferenz begrenzt die Aussagekraft. Kein neuronaler Vorteil beobachtet.

[JSON](v13/scores.json) · [V13.0](v13/de.md)

## Evidenz und Grenzen

**IMPLEMENTED** — Zeitfenster und Evidenzrevision

**FORMALLY VERIFIED** — 26 Lean-Deklarationen insgesamt, davon 11 in V13. Darunter diskreter Beginn und alternative Begründungen.

**EXPERIMENTALLY SUPPORTED** — H1–H4 der Richtung nach nur gegenüber B in der Simulation. H1 bestraft verpasste Öffnungen.

**EXPERIMENTALLY REJECTED** — Operatives H5-Kriterium. F brauchte mehr Abfragen und Zeit als B.

**HYPOTHETICAL** — Universelle oder quantenphysikalische Deutung

**UNKNOWN** — Gesamtnutzen, Energie, allgemeine Überlegenheit und Originalität

**NOT EXECUTED** — Autonome neuronale Steuerung in diesem Pilotversuch

[Lean 4](11-Formal-Proofs/README.md) · [Lean · log](v13/lean-check.txt) · [Registry](SCIENTIFIC_STATUS.md) · [Counterexamples](COUNTEREXAMPLES.md)

## Forschungsgeschichte

V9 ist die früheste hier erhaltene Quelle. V10 führte das Diagnosesystem MIDE ein. V11 erfasst Modellrevisionen und Kosten. V12 trennt bestätigte von plausiblen Pfaden. V13 ordnet Belege einzelnen Episoden zu.

[V9](01-Origins/V9.0.ro.txt) · [V10](mide/RESULTS.md) · [V11](v11/README.md) · [V12](v12/RESULTS.md) · [V13](v13/README.md) · [Git](CHANGELOG.md)

![V9 → V13](docs/assets/history-de.svg)

## Reproduktion und Kritik

Im Projektverzeichnis mit Python 3.11+ ausführen. Die Validierung prüft gespeicherte Ergebnisse offline. Der Leitfaden umfasst 67 Tests und Lean 4.14.0 mit Mathlib. Als Nächstes sind stärkere Vergleichsmethoden und Kosten der Evidenzpflege zu untersuchen.

~~~sh
sha256sum -c v13/recovered.sha256
python3 -IS v13/validate.py
~~~

[Reproduction](REPRODUCIBILITY.md) · [Roadmap](RESEARCH_ROADMAP.md) · [Questions](OPEN_QUESTIONS.md)

## Publikationen und Beiträge

Zitieren Sie Mihai-Bogdan Simion, Moment Theory V13.0, Repository-URL und genauen Commit. Reichen Sie ein minimales Gegenbeispiel mit Annahmen und reproduzierbaren Schritten ein. Keine Lizenz gewählt.

[PDF · V13](v13/brief.pdf) · [CITATION.cff](CITATION.cff) · [Contribute](CONTRIBUTING.md) · [Literature](v13/LITERATURE.md) · [Bibliography](BIBLIOGRAPHY.md)
