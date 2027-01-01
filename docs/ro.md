# Teoria Momentului
Fondator și autor al conceptului — Mihai-Bogdan Simion. Proiect de cercetare. [Textul V9.0](../01-Origins/V9.0.ro.txt) este separat de [formalizarea ulterioară](../MATHEMATICAL_FOUNDATIONS.md).

Fixăm obiectivul, configurația, timpul și acțiunile observatorului. Dacă niciun plan admisibil nu atinge obiectivul, imposibilitatea este relativă la aceste condiții. Fereastra cuprinde pornirile fezabile. Frontiera ei poate include o pornire reușită chiar la termen. În timp discret urmărim separat schimbările de stare.

Pentru clase de strategii incluse una în alta, decalajul dintre probabilitățile optime este nenegativ. El poate persista dacă informația lipsește. Rezerva temporală scade cu durata minimă a execuției. La rezervă zero contează dacă minimul poate fi atins.

Rulați comenzile din [ghid](../README.md). [Rezultatele](../13-Experiments/results.json) acoperă memoria, cheia, ferestrele, pierderea accesului, execuția, două medii și latența. Un avertisment cu două unități înainte de termen este tardiv pentru o acțiune de trei unități. Modelul REGENESIS este ilustrativ. Ipotezele despre Totalitate rămân filosofice.

## V10.0 · MIDE
[Rapoartele](../mide/RESULTS.md) folosesc un graf simulat de 20 de stări. Verificatorul [independent](../mide/check.py) primește modelul de încredere și raportul separat. Un traseu dovedește accesul. O mulțime închisă care include începutul și exclude ținta dovedește inaccesibilitatea în model. UNKNOWN suspendă verdictul. Un cost infinit cere eliminarea tuturor intervențiilor admise. Creditele sunt fictive. Durata, energia și celelalte resurse rămân coordonate distincte. Indicele zero admite inclusiv o oportunitate punctuală. Nicio ipoteză metafizică nu este necesară.

## V12.0 · Accesibilitate bazată pe dovezi
Un traseu în graful confirmat primește un certificat limitat la condițiile înregistrate. O mulțime închisă în graful plauzibil exclude obiectivul numai în model. Dacă doar graful superior admite un traseu, verdictul este UNKNOWN. Acoperirea realității de cele două grafuri rămâne o ipoteză. Stările includ modul de intrare și ieșire pentru a evita combinarea unor pași incompatibili.

În [studiul pilot](../v12/RESULTS.md), 30 de sarcini simulate au fost rulate în trei configurații și două ordini. Qwen2.5-0.5B a rezolvat 2 fără ajutor, 7 cu lista de verificare și 5 cu MIDE. În configurația MIDE a ales mereu repararea primei condiții. Toate cele 90 de decizii s-au repetat. Nu există dovada unei economii generale sau a îmbunătățirii capacității neuronale. [Protocol](../v12/PROTOCOL.md) · [Reproducere](../v12/README.md)

## V13.0
[Raport despre timpul accesului, întârziere și revizuire](../v13/ro.md) · [Sinteză academică](../v13/brief.pdf)
