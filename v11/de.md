# V11.0 · Modellentwicklung und Wirtschaftlichkeit der Diagnose

**MIDE-REAL-001 · 1. Januar 2027.** Die Mali-G57 MC2 wurde erkannt. Qwen3-4B lief mit 4 von 37 Schichten auf der GPU. Für die primäre Konfiguration empfehlen wir weiterhin die CPU. Im Median erreichte die CPU 4,46 Token/s (4,16–4,53), der Vulkan-Mischbetrieb 0,40 (0,38–0,41). Die Eingaberaten betrugen 4,03 und 0,23 Token/s. Die erste Ausgabe erschien nach 13,31 bzw. 64,81 Sekunden. Die Gesamtlaufzeiten lagen bei 20,71 und 140,54 Sekunden. Je drei Messungen mit vier Threads und Kontextgröße 4096 wurden abgeschlossen. Ein früherer CPU-Versuch wurde nach 106 Sekunden wegen hoher Swap-Nutzung abgebrochen. Die Ausgaben waren innerhalb jeder Betriebsart reproduzierbar, unterschieden sich aber zwischen den Betriebsarten. Die Ausgabequalität bleibt ungeklärt.

Der Android-Lader lehnte den temporären Arch-Pfad ab. Dieselbe Bibliothek unter einem Termux-Pfad ermöglichte die Registrierung. Erst nach erfolgreicher Ausführung erhielt V4 die letzte Kante. Frühere negative Zertifikate gelten nur für ihr jeweiliges Modell. Die erste erfolgreiche GPU-Ausführung endete etwa 359 Sekunden nach Beginn der Bestandsaufnahme, die Messreihe nach etwa 674 Sekunden. Davon entfielen geschätzt 16 Sekunden auf die anfängliche Modellierung. Arbeitsaufwand, Temperatur, Energie und physischer GPU-Spitzenverbrauch bleiben unbekannt. Ohne unabhängige Vergleichsgruppe ist keine Ersparnis durch MIDE belegt.

[Messwerte](real/summary.json) · [Modellverlauf](device-history.json) · [Rohdaten](real/raw)

Zwei [nachträgliche Tests](real/nohost) mit --no-host ergaben 1,24 und 1,45 Token/s bei höheren beobachteten Swap-Spitzen als in der ersten Vulkan-Messreihe. Die Ursache bleibt offen. Die CPU bleibt die Empfehlung.
