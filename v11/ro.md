# V11.0 · Evoluția modelelor și economia diagnosticării

**MIDE-REAL-001 · 1 ianuarie 2027.** Am confirmat enumerarea Mali-G57 MC2 și inferența hibridă Qwen3-4B pe Android. Dintre cele 37 de straturi numărate de executor, 4 au fost transferate pe GPU. Pe acest telefon, cu setările primare, CPU a fost mai rapid. Recomandăm păstrarea modului CPU implicit.

|Indicator, mediană din 3 probe|CPU|Hibrid Vulkan|
|---|---:|---:|
|Procesare prompt, tokeni/s|4,03|0,23|
|Generare, tokeni/s|4,46|0,40|
|Interval generare, tokeni/s|4,16–4,53|0,38–0,41|
|Primii octeți afișați, s|13,31|64,81|
|Încărcare raportată intern, s|2,73|47,82|
|Durata procesului, s|20,71|140,54|
|Maxim RSS eșantionat, KiB|3 085 572|2 894 548|
|Maxim swap eșantionat, KiB|162 008|934 912|
|Finalizări|3/3|3/3|

Am păstrat proba CPU întreruptă după 106 s separat. Rulările pereche au folosit același fișier, aceeași intrare, 4 fire, context 4096 și 32 de tokeni solicitați. Cele 11 poziții de intrare și 31 de pași de decodare măsurați coincid. În fiecare mod textul s-a repetat, dar textele celor două moduri diferă. Nu am demonstrat calitate echivalentă. Timpul până la primul octet include pornirea și eventuale întârzieri de afișare. Contorul intern de încărcare se poate suprapune cu procesarea intrării. Energia, temperatura și maximul fizic de memorie GPU sunt necunoscute.

Inițial lista de dispozitive era goală. Modulul Termux existent în catalog a fost descărcat separat și verificat. Încărcarea din directorul temporar Arch a eșuat. Mutarea copiei într-o cale Termux a permis enumerarea. Abia execuția încheiată a justificat adăugarea muchiei finale în V4. Certificatul negativ anterior rămâne valabil numai pentru reprezentarea sa.

De la inventariere au trecut aproximativ 359 s până la prima inferență hibridă finalizată și 674 s până la sfârșitul seriei. Intervalul inițial atribuit aproximativ modelării este de 16 s. Efortul uman integral rămâne necunoscut. Nu există o probă tradițională independentă. Avantajele de timp, energie și cost rămân UNKNOWN. Nicio oră economisită nu este demonstrată.

[Date brute](real/raw) · [Metodă și limitări](real/README.md) · [Evoluție](device-history.json) · [Economie](real/timing.json)

În două [probe exploratorii](real/nohost) ulterioare cu --no-host am măsurat 1,24 și 1,45 tokeni/s, cu maxime de swap mai mari decât în seria hibridă primară. Nu am izolat mecanismul fizic al diferenței. Recomandarea CPU rămâne valabilă.
