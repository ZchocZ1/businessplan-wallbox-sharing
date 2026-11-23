# 7a Kostenstruktur: interne und externe Aufwendungen (Entwurf)

Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-9 (`ABGABENPLAN.md`) · Verantwortlich: Ben

Grundlage: `finanzen/kapitalbedarf-kostenpositionen.xlsx` (31 Positionen, bisher ohne Beträge), `recherche/kosten-belegte-preise.md`, `recherche/zahlungsdienstleister.md`, `finanzen/unit-economics.md`, `finanzen/marktgroesse-szenarien.md`, `kapitel/05a-ressourcen.md`, `kapitel/05b-rollen-kompetenzbereiche.md`, `kapitel/00d-geschaeftsmodell-zielmarkt-beschluesse.md`, `Produktpolitik/Produktpolitik.md`.

**Regel für Zahlen:** Beträge stehen nur mit Quelle (Listenpreis, Abruf) oder als Annahme mit ID (A-nn). Alles andere ist **„offen“**, mit Hinweis, welches Angebot fehlt. „Offen“ heißt nicht „kostenlos“. Rechenbeispiele sind als solche gekennzeichnet und keine Schätzung. Die Zuordnung intern/extern ist ein **Vorschlag**, die Gruppe bestätigt.

## 1 Kernaussagen (Überblick)
1. **Die Kostenstruktur ist extern geprägt:** 23 von 31 Positionen sind Zukäufe, 4 sind rein intern, 3 gemischt, 1 ist die Reserve. Grund: 5 bis 10 Stunden je Person und Woche (A-05), keine belegte Software- oder Hardware-Entwicklung im Team, Zulassungs- und Zahlungsfragen mit Spezialwissen.
2. **Intern bleibt, was den USP und die Kundenbeziehung trägt:** Steuerung, Anbieter-Akquise, Marke, Support im Pilot, später die Marktplatzlogik.
3. **Der Aufwand läuft in Wellen:** erst Einmalkosten für Entwicklung, Zulassung und Recht (Aufbaujahr), dann im Pilot laufende und mengenabhängige Kosten (Fertigung, Logistik, Zahlung, Support), danach Personal.
4. **Die Kosten pro Anbieter entscheiden:** Der Deckungsbeitrag I je Anbieter beträgt in den Szenarien 0,37 / 10,02 / 30,36 € je Monat. Alle übrigen Kosten (Gadget, Akquise, Support, Versicherung, Fixkosten) müssen daraus gedeckt werden; er ist eine Obergrenze.
5. **Ausgaben folgen den Gates:** Teure externe Posten (Entwicklung, Fertigung) erst nach der Klärung von Eichrecht (N-2) und Recht/Zahlung (N-3); sonst droht Geld in ein nicht zulassungsfähiges Gadget zu fließen.

## 2 Begriffe und Einteilung (Klärung vom 2026-11-23)
Die Aufgabe spricht von „interner und externer Kappa“; die Gruppe liest das als **interne und externe Kosten**.

| Begriff | Bedeutung hier | Beispiele |
|---|---|---|
| **Interne Kosten** | Leistungen, die wir **selbst erbringen** (Eigenleistung) | Teamarbeitszeit, Steuerung, Akquise vor Ort, Support im Pilot, später eigene Entwickler |
| **Externe Kosten** | Alles, was wir **bei Dritten einkaufen** | App-Entwicklung, Gadget-Fertigung, Zahlungsdienstleister, Fulfillment, Versicherung, Amts- und Notargebühren |
| **Gemischt** | Interner Arbeitsanteil plus zugekaufter Anteil | Anbieter-Akquise (Teamzeit plus Material), Website und Branding |

Weitere Einteilungen, die in der Tabelle in Abschnitt 3 mitgeführt werden:

| Einteilung | Ausprägungen | Bedeutung |
|---|---|---|
| Zahlungswirkung | zahlungswirksam / kalkulatorisch | Nur zahlungswirksame (externe) Kosten bestimmen den **Kapitalbedarf**. Kalkulatorische Kosten (unbezahlte Teamzeit) zeigen den wahren Aufwand, fließen aber **nicht** in den Kapitalbedarf. Beides nicht vermischen. |
| Häufigkeit | einmalig / laufend | Einmalig: Entwicklung, Zulassung, Gründung. Laufend: Hosting, Versicherung, Support, Zahlung. |
| Verhalten | fix / variabel | Fix: unabhängig von der Menge. Variabel: hängt an Ladevorgängen, aktiven Anbietern oder Gadgets. |
| Phase | Vorbereitung (= Gründungs- und Aufbaujahr) / Pilot / Skalierung | Phasen wie in der Excel-Tabelle (Vorschlag, Gruppe bestätigt). |

## 3 Zuordnung der 31 Kostenpositionen
Betrag: belegter Listenpreis (Quelle in Abschnitt 5.1), Annahme-ID oder „offen“.

| Nr. | Position | Zuordnung | Phase | Art / Verhalten | Betrag / Beleg |
|---|---|---|---|---|---|
| 1 | App-MVP (Vermittlung, Abrechnung) | **extern** (Agentur, Freelancer oder White-Label); Steuerung intern (R1) | Vorbereitung | einmalig, fix | offen (Angebote) |
| 2 | White-Label-/Plattformlizenz | **extern** | Pilot | laufend, fix | offen |
| 3 | Backend, Hosting, Betrieb (EU) | **extern** | Pilot | laufend, überwiegend fix | offen (Preisliste Cloud) |
| 4 | Eigenentwicklung Radar und Reservierung | **intern**; ohne Entwickler im Team nur über Einstellung oder Zukauf | Skalierung | einmalig, fix | offen |
| 5 | Gadget-Anbindung und Firmware | **intern** (Eigenbesitz); Hardware-Know-how fehlt, Machbarkeit offen | Skalierung | einmalig, fix | offen |
| 6 | App-Store-Konten und Tools | **extern** | Pilot | laufend, fix | Apple 99 USD je Jahr, Google 25 USD einmalig (K-03, K-04); Euro nicht belegt |
| 7 | Zahlungsdienstleister | **extern** | Pilot | laufend, **variabel** | Beispiel Stripe: Karte EWR 1,5 % + 0,25 €, Connect 2 € je aktivem Anbieter und Monat (K-05; kein Anbieterbeschluss) |
| 8 | Gadget-Design und Entwicklung | **extern** | Vorbereitung | einmalig, fix | offen |
| 9 | Prototypen und Tests | **extern** | Vorbereitung | einmalig, fix | offen |
| 10 | Zertifizierung (Eichrecht, CE) | **extern** | Vorbereitung | einmalig, fix | offen |
| 11 | Fertigung: Erstserie, Mindestabnahme | **extern** | Pilot | einmalig, variabel (je Gadget) | offen (A-02) |
| 12 | Vorfinanzierung Gadgets (Pfandmodell) | **extern** (Kapitalbindung; Pfand ist Verbindlichkeit, kein Erlös) | Pilot | einmalig, variabel | offen (A-02, A-03) |
| 13 | Lager, Versand, Rücknahme | **extern** (Fulfillment, Beschluss E-1) | Pilot | laufend, variabel (je Gadget) | offen |
| 14 | Rechtsform und Gründung | **extern** (Notar, Register) | Vorbereitung | einmalig, fix | Handelsregister GmbH/UG 225 € (K-02); Notar offen |
| 15 | Marke und Domain | **extern** (Amtsgebühr); Prüfung intern (R4) | Vorbereitung | einmalig, fix | DPMA 290 € elektronisch bis drei Klassen (K-01); Domain offen |
| 16 | Patent/Gebrauchsmuster (Gadget) | **extern** | Vorbereitung | einmalig, fix | offen |
| 17 | Verträge, AGB, Datenschutz | **extern** (Kanzlei, Beratung); Abstimmung intern (R6) | Vorbereitung | einmalig, fix | offen |
| 18 | Versicherungen des Unternehmens | **extern** | Pilot | laufend, fix | offen (Z-12) |
| 19 | Steuerberatung und Buchhaltung | **extern** | Pilot | laufend, fix | offen |
| 20 | Behördliche Meldungen | **extern** (Gebühren); Aufwand intern (R6) | Vorbereitung | einmalig, fix | offen (Z-4) |
| 21 | Anbieter-Akquise in zwei Pilotregionen | **gemischt**: Teamzeit (R3) plus Material, Veranstaltungen, Anzeigen | Pilot | laufend, variabel | offen (A-24) |
| 22 | Website, Branding, Material | **gemischt**: Konzept intern (R4), Gestaltung und Druck extern | Vorbereitung | einmalig, fix | offen |
| 23 | Nutzer-Akquise (Fahrer) | **gemischt**: Teamzeit (R4) plus Werbebudget | Pilot | laufend, variabel | offen (A-25) |
| 24 | Pilot-Aktionen und Anreize | **extern** | Pilot | einmalig, variabel | offen |
| 25 | Externe Berater und Mentoren | **extern** | Vorbereitung | laufend, fix | offen |
| 26 | Kundensupport | **intern** im Pilot (App und E-Mail, Option A); später Personal oder Dienstleister | Pilot | laufend, variabel (je aktivem Nutzer) | offen (Stunden × A-21, A-26) |
| 27 | Gründergehälter / Aufwandsentschädigung | **intern** | Skalierung | laufend, fix | offen; derzeit nicht vorgesehen |
| 28 | Büro, Software, Kommunikation | **extern** (Sachkosten) | Pilot | laufend, fix | offen |
| 29 | Reisekosten, Partnertermine | **extern** (Sachkosten) | Pilot | laufend, variabel | offen |
| 30 | Kapitalbeschaffungskosten | **extern** | Skalierung | einmalig, fix | offen |
| 31 | Puffer für Unvorhergesehenes | neutral (Aufschlag auf die Summe) | alle | einmalig | Prozentsatz offen (A-23) |

### 3.1 Auswertung der Tabelle
| Sicht | Ergebnis |
|---|---|
| Zuordnung | 23 extern, 4 intern (Nr. 4, 5, 26, 27), 3 gemischt (Nr. 21 bis 23), 1 neutral (Nr. 31) |
| Phase | Vorbereitung 11 (10 extern, 1 gemischt) · Pilot 15 (12 extern, 2 gemischt, 1 intern) · Skalierung 4 (3 intern, 1 extern) · alle Phasen 1 (Reserve) |
| Häufigkeit | 17 einmalig, 14 laufend |
| Belegte Beträge | nur 4 Positionen (Nr. 6, 7, 14, 15), jeweils nur für einen Teil; 27 sind offen |

**Lesart:** Das Aufbaujahr besteht fast nur aus externen Einmalkosten, der Pilot aus externen und mengenabhängigen laufenden Kosten, und erst die Skalierung verschiebt Kosten ins Unternehmen (Personal, Eigenentwicklung).

## 4 Interne Kosten
### 4.1 Teamzeit (kalkulatorisch)
Das Team besteht aus 6 Personen (DHBW, duales Studium) mit **5 bis 10 Stunden je Person und Woche** (A-05). Rechenweg (keine Prognose; 52 Wochen, Prüfungs- und Urlaubszeiten nicht abgezogen):

| Größe | Untergrenze (5 h) | Obergrenze (10 h) |
|---|---|---|
| Stunden je Person und Jahr | 5 × 52 = 260 h | 10 × 52 = 520 h |
| Stunden je Monat, ganzes Team | 6 × 5 × 52 / 12 = **130 h** | 6 × 10 × 52 / 12 = **260 h** |
| Stunden je Jahr, ganzes Team | **1.560 h** | **3.120 h** |
| Bewertung in Euro | Stunden × kalkulatorischer Stundensatz **A-21 (offen)** | dito |

Der Stundensatz ist **nicht belegt und nicht angenommen**; die Gruppe legt ihn mit Quelle fest (z. B. Vergleich mit einer Werkstudentenstelle oder einem Freelancer-Satz). Bis dahin zeigt die Kostenstruktur die **Stunden**, nicht Euro.

**Einordnung:** 3.120 Stunden im Jahr entsprechen rechnerisch etwa 1,5 Vollzeitstellen (bei angenommenen rund 2.000 Jahresstunden je Vollzeitstelle; Vergleichswert frei gesetzt, nicht belegt). Der Aufwand eines Aufbaujahres mit Entwicklung, Zulassung und Pilotvorbereitung übersteigt diese Kapazität sehr wahrscheinlich; **das ist der Grund für den hohen externen Anteil.**

### 4.2 Verteilung der Teamzeit nach Rollen (Vorschlag, Zeitanteile nicht erhoben)
| Rolle | Person | Interner Aufwand (Aufgaben) | Hängt zusammen mit Position |
|---|---|---|---|
| R1 Produkt und Software | Damian | Anforderungen und Steuerung der externen App-Entwicklung, technisches Datenschutzkonzept, Kompatibilitätsliste | 1, 3, 4, 17 |
| R2 Hardware, Zertifizierung, Logistik | Jannik | Steuerung Gadget-Entwicklung und Fertigung, Eichrecht-Anfragen, Fulfillment-Dienstleister, Pfandprozess | 5, 8 bis 13 |
| R3 Anbieter-Akquise und Pilot | Niclas | Gespräche mit Anbietern und Partnern, Umfrage und Interviews, Pilotbetrieb | 21, 26 |
| R4 Marketing und Marke | Gregor | Marke, Kommunikation, Fahrer-Gewinnung, Markenprüfung | 15, 22, 23 |
| R5 Finanzen und Förderung | Tim | Finanzplan, Annahmenliste, Förderanträge | 19, 30, 31 |
| R6 Recht, Partner, Organisation | Ben | Rechtsfragen, Zahlungsdienstleister, Versicherer, Verträge, Projektorganisation, Eskalation im Support | 14, 17, 18, 20 |

### 4.3 Weitere interne Positionen
- **Support im Pilot (Nr. 26):** durch das Team (Option A: App und E-Mail, Eskalationsweg). Aufwand wächst mit den aktiven Nutzern: Supportstunden = aktive Nutzer × Stunden je Nutzer und Monat (A-26 offen). Ab einer vom Pilot zu bestimmenden Menge wechselt der Support zu Personal oder Dienstleister (dann extern oder Personalkosten).
- **Eigenentwicklung (Nr. 4, 5):** Beschluss I.5 sieht die App-Kernlogik als Eigenbesitz. Der Studiengang belegt keine Entwicklungskompetenz (`05a`, Abschnitt 4). Interne Kosten entstehen daher erst, wenn Entwickler eingestellt werden (Nr. 27) oder Kompetenz aufgebaut wird. Bis dahin ist Entwicklung faktisch extern; **Quellcode-Rechte und Dokumentation sichern**, damit der spätere Eigenbau möglich bleibt.
- **Gründergehälter (Nr. 27):** derzeit nicht vorgesehen (Studierende im dualen Studium); Entscheidung der Gruppe offen.

### 4.4 Lücke in der Excel-Tabelle
Die Tabelle führt die **unbezahlte Teamzeit nicht**. Vorschlag: eine Merkposition „Kalkulatorische Teamzeit (unbezahlt)“ **außerhalb** der Summe des Kapitalbedarfs (Stunden × A-21). Änderung der Datei liegt bei Tim (R5); ich habe sie **nicht** vorgenommen.

## 5 Externe Kosten
### 5.1 Belegte Beträge (Listenpreise, keine Angebote)
Quelle: `recherche/kosten-belegte-preise.md` und `recherche/zahlungsdienstleister.md`, Abruf 2026-10-26.

| Position | Betrag | Quelle |
|---|---|---|
| Marke DPMA, bis drei Klassen | 290 € (elektronisch), 300 € (Papier); ab der vierten Klasse je 100 € | https://www.dpma.de/service/gebuehren/marken/index.html |
| Handelsregister, Ersteintragung GmbH/UG | 225,00 € (mit Sacheinlage 360,00 €); Fassungsstand vor Verwendung prüfen | https://www.gesetze-im-internet.de/hreggebv/anlage.html |
| Apple Developer Program | 99 USD je Jahr (Euro nicht belegt) | https://developer.apple.com/programs/enroll/ |
| Google Play Console | 25 USD einmalig (Euro nicht belegt) | https://support.google.com/googleplay/android-developer/answer/6112435 |
| Zahlungsdienstleister (Beispiel Stripe) | Karte EWR 1,5 % + 0,25 €; SEPA-Lastschrift 0,35 €; Connect 2 € je aktivem Konto und Monat, 0,25 % + 0,10 € je Auszahlung | https://stripe.com/de/pricing, https://stripe.com/de/connect/pricing (kein Anbieterbeschluss) |
| Vergleich Mollie | Karte EWR-Verbraucher 1,80 % + 0,25 €; SEPA 0,35 €; Connect-Gebühr nicht genannt | https://www.mollie.com/de/pricing |

Summe der **belegten Amtsgebühren**: Handelsregister 225 € + DPMA 290 € = **515 €** (ohne Notar, Anwalt, Domain). Nicht verwendbar, bis eine Primärquelle gelesen ist: EU-Marke, Notar, Steuerberatung, Gewerbeanmeldung (Ratgeberwerte).

### 5.2 Externe Kostenblöcke
| Block | Positionen | Treiber | Zeitpunkt | Stand |
|---|---|---|---|---|
| Software und Plattform | 1, 2, 3, 6 | MVP-Umfang, Wahl White-Label oder Agentur | Aufbau, dann laufend | Angebote fehlen |
| Gadget-Entwicklung und Zulassung | 8, 9, 10, 16 | Machbarkeit (Option A oder B), Eichrecht, CE | Aufbau | Machbarkeit offen (Gate N-2) |
| Gadget-Fertigung und Logistik | 11, 12, 13 | **Stückzahl**, Herstellkosten (A-02), Pfand (A-03), Rückgabequote, Defektquote | Pilot | Angebote fehlen |
| Zahlung | 7 | **Umsatz und Zahl der Vorgänge**, Zahlart-Mix (A-17) | ab Pilot | Listenpreise belegt, kein Anbieter gewählt |
| Recht und Verwaltung | 14, 15, 17, 18, 19, 20 | Rechtsform, Markenklassen, Umfang der Verträge | Aufbau, dann laufend | Amtsgebühren teils belegt |
| Marketing und Vertrieb (extern) | 21 bis 24 | Zahl Regionen, gewonnene Anbieter und Fahrer | Pilot | offen |
| Beratung, Betrieb, Reisen, Finanzierung | 25, 28, 29, 30 | Umfang, Dauer | Aufbau bis Skalierung | offen |

### 5.3 Zahlungskosten im Detail (einziger belegter variabler Block)
Rechenbeispiel aus den Szenarien (`unit-economics.md`; Annahmen A-14 bis A-17, Preise brutto): Ein Ladevorgang mit 20 kWh kostet den Fahrer im realistischen Szenario 11,00 €.

| Posten je Ladevorgang (realistisch) | Rechnung | Betrag |
|---|---|---|
| Kartengebühr (Stripe, Listenpreis) | 1,5 % × 11,00 € + 0,25 € | 0,415 € (3,8 % des Umsatzes) |
| Provision (im Preis enthalten, 15 %) | 15 % × 11,00 € | 1,65 € |
| Anteil Kartengebühr an der Provision | 0,415 / 1,65 | rund 25 % |

Dazu kommen Connect-Fixkosten je aktivem Anbieter und Monat (2 € plus Auszahlungsgebühr). **Folge:** Bei kleinen Beträgen frisst die Festgebühr von 0,25 € je Vorgang einen großen Teil der Provision. SEPA-Lastschrift (0,35 € fix) ist bei höheren Beträgen günstiger, bei kleinen nicht; der Zahlart-Mix (A-17) und die Wahl des Anbieters sind daher Kostentreiber.

### 5.4 Kosten über den Lebenszyklus eines Anbieters
Eine Kernsicht für den Break-even: Jeder Anbieter verursacht einmalige und laufende Kosten.

| Art | Posten | Intern/extern | Stand |
|---|---|---|---|
| einmalig | Akquise (Ansprache, Gespräche, Material) | gemischt | A-24 offen |
| einmalig | Gadget: Herstellung, Verpackung, Versand, Einrichtungshilfe | extern (Support intern) | A-02 offen |
| einmalig, rückholbar | Pfand (Verbindlichkeit; Kapitalbindung bis Rückgabe) | extern (Zahlungsdienstleister) | A-03 offen |
| laufend | Zahlungsgebühren je Vorgang, Connect 2 € je Monat | extern | Listenpreis belegt |
| laufend | Support, Versicherungsanteil, Hosting-Anteil | intern/extern | offen |
| am Ende | Rückholung, Prüfung, Wiederaufbereitung oder Ersatz des Gadgets; Defektfälle (Garantie G-1) | extern | Rückgabe- und Defektquote offen |

## 6 Eigenleistung oder Zukauf: Entscheidungslogik (Make or Buy)
Fünf Kriterien, bewertet als Einschätzung der Gruppe (nicht belegt). **+** = spricht für intern, **−** = spricht für extern.

| Bereich | Strategische Bedeutung (Kernkompetenz) | Know-how im Team | Zeit im Team (A-05) | Regulierung/Haftung | Ergebnis |
|---|---|---|---|---|---|
| Marktplatzlogik, Radar, Reservierung | + hoch (Beschluss I.7) | − fehlt | − knapp | o | **extern starten, intern aufbauen** (Eigenbesitz sichern) |
| MVP-App, Hosting | o | − | − | o | **extern** |
| Gadget-Hardware, Fertigung | o (Befähiger) | − | − | − Eichrecht, CE | **extern** (Auftragsfertigung, Beschluss) |
| Gadget-Firmware, Messlogik | + hoch (USP) | − | − | − Eichrecht | **extern entwickeln, Rechte intern halten** |
| Zahlung, Pfand, Auszahlung | o | − | − | − Lizenzfragen (Z-3) | **extern** (Zahlungsdienstleister) |
| Lager, Versand, Rückholung | − gering | o | − | o | **extern** (Fulfillment, Beschluss E-1) |
| Versicherung | − gering | − | − | − Eigenrisiko vermeiden | **extern** (Partnerversicherer, D-3) |
| Anbieter-Akquise, Partnerbeziehungen | + hoch (Netzwerkeffekt) | + vorhanden (R3) | o | o | **intern**, Material extern |
| Marke und Kommunikation | + hoch | + (R4) | o | − Markenrecht | **intern steuern**, Gestaltung extern |
| Support | + mittel (Vertrauen) | o | − wächst | o | **Pilot intern**, danach extern oder Personal |
| Recht, Steuern | − gering | − | − | − Haftung | **extern**, Koordination intern (R6) |

**Herausgestellt:** Wir kaufen die **Fähigkeiten zu**, die nicht unser Wettbewerbsvorteil sind oder reguliert werden (Hardware, Zahlung, Logistik, Recht). Wir halten die Fähigkeiten **intern bzw. im Eigenbesitz**, die den USP und die Marktbeziehung bilden (Marktplatzlogik, Nutzerdaten, Marke, Akquise). Risiko des Zukaufs: Abhängigkeit von Partnern (Preise, Mindestabnahme, Ausfall); Gegenmaßnahmen siehe Abschnitt 9.3.

## 7 Kostenrahmen aus den Szenarien (Deckung der übrigen Kosten)
Pilot, zwei Regionen, pro Jahr; Szenarien aus Annahmen, **keine Prognose** (`finanzen/marktgroesse-szenarien.md`, `unit-economics.md`, `Produktpolitik/Produktpolitik.md` 12.4).

| Größe | Pessimistisch | Realistisch | Optimistisch |
|---|---|---|---|
| Aktive Anbieter | 20 | 60 | 120 |
| Umsatz (Fahrer zahlt) | 10.800 € | 79.200 € | 288.864 € |
| Provision (Plattformerlös) | 1.080 € | 11.880 € | 57.773 € |
| **Externe variable Kosten: Zahlungsgebühren** (Provision − DB I) | rund 991 € | rund 4.666 € | rund 14.055 € |
| **Deckungsbeitrag I** (Obergrenze) | 89 € | 7.214 € | 43.718 € |
| Rechenhilfe: DB I je Anbieter und Jahr | 4,45 € | 120,23 € | 364,32 € |

**Lesart der letzten Zeile:** Ein Anbieter trägt im Jahr höchstens diesen Betrag zur Deckung **aller** übrigen Kosten bei (Gadget, Akquise, Support, Versicherung, Hosting, Fixkosten). Beispiel: Kostet allein das Gadget (A-02) mehr als 120 € je Anbieter, ist es im realistischen Szenario im ersten Jahr nicht gedeckt; im pessimistischen Szenario trägt schon ein Gadget für wenige Euro das Modell nicht. Das ist eine Rechenhilfe, keine Schätzung der Gadget-Kosten.

**Folgerungen für die Kostenstruktur:**
1. **Variable Kosten niedrig halten:** Gadget-Kosten je Stück, Versand und Rückholung sind der größte beeinflussbare Hebel.
2. **Fixe Kosten schlank halten:** Fixkosten verteilen sich nur bei steigender Anbieterzahl (Break-even je Region = Fixkosten / DB I je Anbieter, `unit-economics.md`, Abschnitt 4).
3. **Zusatzerlöse (Reservierungsgebühr E-5) und die Auslastung (A-15) stützen die Rechnung;** sie sind unbelegt und im Szenario mit null angesetzt.

## 8 Verlauf über die Phasen
| Phase | Schwerpunkt der Kosten | Anteil intern/extern | Kapitalwirkung |
|---|---|---|---|
| **Gründungs- und Aufbaujahr** (Vorbereitung; Dauer A-22 offen) | Einmalkosten: MVP, Gadget-Design und Prototypen, Zertifizierung, Rechtsform, Marke, Verträge, Branding, Berater | überwiegend **extern** (10 von 11 Positionen); intern: Steuerung, Recherche, Gespräche | hoher Kapitalbedarf **vor** den ersten Einnahmen |
| **Pilot 2027** (Mannheim–Heidelberg, Odenwald) | Fertigung Erstserie, Vorfinanzierung Gadgets, Zahlungsgebühren, Hosting, Akquise, Support, Versicherung, Steuerberatung | **extern** wächst mit Stückzahl und Umsatz; **intern** Akquise und Support | Kapitalbindung durch Gadgets bis zur Aktivierung bzw. Rückgabe |
| **2028–2029** (weitere Regionen, qualitativ) | variable Kosten je Region; Support wird Personal oder Dienstleister; Beginn Eigenentwicklung | Anteil intern steigt (Personal) | Finanzierung über Pilotergebnisse, Investor (Beschluss E-6) |
| **2030–2031** (bundesweit, DACH nur Option, qualitativ) | Marketing und Personal dominieren; Skaleneffekte bei Zahlung und Fertigung möglich (nicht belegt) | ausgewogener; Zahlen offen | Break-even je Region als Ziel |

## 9 Steuerung der Kosten
### 9.1 Ausgabenreihenfolge nach Gates (Empfehlung)
| Stufe | Ausgaben | Voraussetzung |
|---|---|---|
| 0 | nahezu kostenlos: Umfrage, Interviews, Anfragen an Eichamt, Angebote einholen, Beratungsgespräche | keine |
| 1 | Rechtsprüfung, Verträge, Rechtsform, Marke | Gates N-3 (Recht, Zahlung) und Markenprüfung (WallShare GmbH Berlin, `Produktpolitik` 11.1); **Markenanmeldung erst nach der Namensprüfung** |
| 2 | MVP-Entwicklung, Gadget-Design, Prototypen, Zertifizierung | Gate N-2 (Eichrecht), erste Nachfragebelege (Gate N-4) |
| 3 | Fertigung Erstserie, Fulfillment, Akquisebudget | Prototyp und Zulassung nachgewiesen; Mindestzahl Interessenten je Region (A-06) |

**Begründung:** Je früher ein Posten anfällt, desto höher ist das Risiko, dass er verloren ist, wenn ein Gate scheitert. Die Reihenfolge begrenzt den möglichen Verlust und stützt das Argument gegenüber Förderstellen und Investoren.

### 9.2 Hebel zur Kostensenkung (Vorschläge, nicht bewertet)
- Option A beim Gadget (Software-Anbindung, kein Elektriker) und Minimalverpackung im Pilot (Produktpolitik 4.1 und 5.4).
- Mehrere Angebote je externem Posten (mindestens zwei bis drei, auch beim Zahlungsdienstleister).
- Förderung prüfen: EXIST, Start-up BW Pre-Seed, KfW StartGeld (`recherche/foerderprogramme.md`); nicht fest einplanen.
- Zahlart-Mix und Auszahlungsrhythmus (z. B. monatlich) so wählen, dass Festgebühren selten anfallen.
- Support durch gute Anleitung und FAQ senken (Ziel: wenige Anfragen je Nutzer).

### 9.3 Risiken der Kostenstruktur
| Risiko | Folge | Gegenmaßnahme (Vorschlag) |
|---|---|---|
| Gadget scheitert an Eichrecht oder CE | Entwicklungs- und Prototypkosten verloren | Ausgaben nach Gates (9.1); Auskunft der Eichbehörde zuerst |
| Mindestabnahme beim Fertiger zu hoch | Kapitalbindung, Lagerbestand | Kleinserie verhandeln; Stückzahl an A-06 koppeln |
| Hohe Abhängigkeit von Agentur oder Zahlungsdienstleister | Preis- und Ausfallrisiko, Wechselkosten | Quellcode-Rechte im Vertrag, Exit-Klausel, zweiter Anbieter prüfen |
| Geringe Auslastung (A-15) | DB I zu klein für Fixkosten | Reservierungsgebühr, Abo nach Pilot, Mindestauslastung als Pilotkennzahl |
| Unterschätzter Support | Teamzeit reicht nicht | Supportstunden im Pilot messen (A-26), früh auf Dienstleister oder Personal umstellen |
| Gadget kommt nicht zurück | Pfand deckt nicht alle Kosten | Pfandhöhe testen (A-03), Rückgabeprozess und Siegel |

## 10 Neue Annahmen (im Glossar als „offen“ angelegt)
| ID | Annahme | Wert | Hinweis |
|---|---|---|---|
| A-21 | Kalkulatorischer Stundensatz für Teamzeit | _offen_ | Quelle für Vergleichssatz nennen |
| A-22 | Dauer des Gründungs- und Aufbaujahres bis Pilotstart | _offen_ | hängt an Gate N-2 |
| A-23 | Reserve (Aufschlag auf die Kostensumme) | _offen_ | Spanne mit Begründung |
| A-24 | Akquisekosten je gewonnenem aktiven Anbieter | _offen_ | siehe `kapitel/04a-marketing-mix-4p.md` |
| A-25 | Akquisekosten je aktivem Fahrer | _offen_ | dito |
| A-26 | Supportstunden je aktivem Nutzer und Monat | _offen_ | im Pilot messen |

## 11 Offene Punkte und nächste Schritte
1. Gruppe bestätigt oder ändert die Zuordnung intern/extern (Abschnitt 3) und die Make-or-Buy-Einschätzung (Abschnitt 6).
2. Stundensatz A-21 festlegen; Merkposition Teamzeit in der Excel-Tabelle ergänzen (Tim, R5).
3. Angebote einholen: Gadget und Fertigung (Jannik), App-MVP und White-Label (Damian), Fulfillment (Jannik), Zahlungsdienstleister (Ben), Versicherung (Ben), Marke und Verträge (Ben, Gregor). Ohne Angebote bleibt der Kapitalbedarf eine leere Struktur.
4. Notar, Steuerberatung, EU-Marke: Primärquellen lesen, Ratgeberwerte nicht übernehmen.
5. Gründergehälter: Gruppenentscheid, ob und ab wann.
6. Begriffsklärung „Kappa“ beim Dozenten absichern, falls etwas anderes gemeint ist (z. B. Kapazität).
7. Konsistenz prüfen mit Kapitel 5 (Organisation), Kapitel 7 (Finanzplan, Tim) und der Präsentation.
