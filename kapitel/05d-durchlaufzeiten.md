# 5d Durchlaufzeiten (Entwurf)

Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-12 (`ABGABENPLAN.md`) · Verantwortlich: Ben

Grundlage: Prozesse in `kapitel/05c-prozesse.md`, Quellen in `recherche/durchlaufzeiten-quellen.md`, Annahmen A-27 bis A-37 in `ANNAHMEN-GLOSSAR.md`, Rechenmodell `finanzen/durchlaufzeit_rechner.py` (Daten: `finanzen/durchlaufzeit_daten.py`). **Alle Tabellen dieser Datei werden aus dem Modell erzeugt.**

## 1 Fragestellung und Kernaussagen
Gefragt ist die **Durchlaufzeit** jedes Prozesses des Unternehmens (mehrere Prozesse getrennt, je Prozess mehrere Wege), berechnet auf **echten Daten** (belegte Zeiten, Fristen) und, wo diese fehlen, auf **Annahmen mit Spanne**.

1. **Pilotstart (Programm-Netzplan, Abschnitt 7):** Vom Aufbaubeginn bis zum Pilotstart vergehen realistisch **463 Tage (15,2 Mon.)** im Normalfall (**220 Tage (7,2 Mon.)** im besten, **997 Tage (32,8 Mon.)** im ungünstigen Fall). Beginnt der Aufbau am 01.12.2026 (Annahme A-22), liegt der Pilotstart im Normalfall bei **Mär 2028**, im besten Fall bei **Jul 2027**, im ungünstigen Fall bei **Aug 2029**. Ein Pilot **im Jahr 2027** (Beschluss I.2) ist danach nur im besten Fall und nur bei sofortigem Start erreichbar.
2. **Engpass ist das Gadget:** Der Weg von der Eichamt-Auskunft über Entwicklung, Prototyp, Feldtest und die beiden Zulassungen bis zur Erstserie (K14, Option A) dauert realistisch **457 Tage (15,0 Mon.)** im Normalfall (217 Tage (7,1 Mon.) im besten, 981 Tage (32,3 Mon.) im ungünstigen Fall). Er liegt auf dem kritischen Pfad des Programms; **Entwicklung und die eichrechtliche Konformitätsbewertung** tragen am meisten bei. Diese Zeiten sind **Annahmen** (keine belegte Dauer gefunden, `recherche/durchlaufzeiten-quellen.md`, Abschnitt C).
3. **Teamzeit streckt die internen Prozesse** meist um den Faktor 1,5 bis 4 (Streckung je Prozess in Abschnitt 4, Wirkung der Teamzeit in Abschnitt 5; Ausreißer sind kurze Fälle wie die Firmware-Fernlösung K11 mit rund 7×). Beispiel Support: Die Erstantwort auf eine Standardanfrage dauert bei 7,5 Stunden Teamzeit je Woche und Person im Mittel **5,7 h** statt 15 Minuten Arbeit; im Notfall mit Bereitschaftsdienst **1,1 h**. Ohne Bereitschaftsplan ist ein Notfall-Versprechen nicht haltbar.
4. **Echtzeitprozesse laufen in Minuten bis Stunden** (Fahrer-Onboarding, Reservierung und Ladevorgang, Nichtnutzung). Dort entscheidet die Technik der Plattform, nicht die Teamzeit.
5. **Geld fließt langsam:** Vom Ende eines Ladevorgangs bis zur ersten Auszahlung an einen neuen Anbieter vergehen im Normalfall **29 Tage**, bei laufender monatlicher Auszahlung **22 Tage** (K6, Karte). Grund: Abwicklungszeiten des Zahlungsdienstleisters (belegt, Stripe: 7 Kalendertage zu Beginn, danach 3 Werktage) und der Auszahlungsrhythmus (Annahme A-33). Das ist für die Anbieter-Akquise und die Liquidität relevant.
6. **Anbieter-Onboarding:** von der Registrierung bis zur Aktivierung realistisch **6,7 Tage** bei Selbstinstallation und **15,9 Tage** bei Einbau durch einen Elektriker (K2, Normalfall).
7. **Datenbasis:** Von **338 Schritten** stützen sich nur **17** (5 %) auf eine belegte Quelle (Q) und 5 auf sekundäre Angaben; **302 (89 %) sind Annahmen**, 13 folgen Beschlüssen oder Repo-Regeln. Die Ergebnisse zeigen **Größenordnung und Engpässe, keine Prognose**. Mit Angeboten und Pilotmessungen werden die Annahmen ersetzt.
8. **Fristen (Abschnitt 6):** Die Umsatzsteuer-Voranmeldung ist im Normalfall nicht in 10 Tagen erledigt, wenn der Prozess erst am Monatsende beginnt; Datenpanne und Auskunftsanfrage bleiben innerhalb der gesetzlichen Fristen.

## 2 Methode
**Durchlaufzeit** = Zeit vom Auslöser bis zum Ergebnis eines Prozesses, einschließlich Wartezeiten (nicht nur Bearbeitungszeit). Bei parallelen Teilwegen zählt der **längste Weg (kritischer Pfad)**; alle anderen Wege haben Puffer.

| Baustein | Festlegung |
|---|---|
| Prozess und Variante | Jeder Prozess (05c) hat einen oder mehrere Wege (Varianten). Berechnet wird je Variante; Schritte ohne Variantenangabe gelten für alle. |
| Schrittzeiten | Je Schritt drei Werte: **minimal, normal, maximal** (Szenarien). Das Maximum ist ein ungünstiger, aber möglicher Fall, **keine** Wahrscheinlichkeitsaussage. Minimum, normal und maximum aller Schritte werden gemeinsam angesetzt (keine Wahrscheinlichkeitsrechnung). |
| Netzplan | Jeder Schritt beginnt, wenn alle Vorgänger fertig sind. Frühestes Ende = Beginn + Dauer. Durchlaufzeit = spätestes Ende aller Schritte; kritischer Pfad = Kette der Vorgänger mit dem spätesten Ende. |
| **Ideal in Arbeitstagen (AT)** | Das Team arbeitet **Vollzeit** (8 Stunden je Arbeitstag) an einem Schritt; externe Dauern in Arbeitstagen; Kalenderfristen von Kalendertagen auf Arbeitstage umgerechnet (× 5/7); Echtzeitschritte in Stunden ÷ 24. Zeigt die Durchlaufzeit ohne Teamengpass. |
| **Realistisch in Kalendertagen (KT)** | Interne Schritte: Aufwand in Stunden ÷ Teamverfügbarkeit je Woche × 7 Tage (**A-28**: 10 / 7,5 / 5 Stunden je Woche und Person für minimal / normal / maximal, abgeleitet aus A-05); externe Schritte: Arbeitstage × 7/5; Kalenderfristen unverändert; Echtzeitschritte in Stunden ÷ 24. Zeigt die Durchlaufzeit **mit** Teamengpass und Wochenenden. |
| Streckung | realistisch (normal) ÷ ideal (normal): Wie viel länger dauert der Prozess durch Teamzeit, Wochenenden und Wartezeiten? |
| Wartezeit auf Gruppentermin | Entscheidungen der Gruppe brauchen einen Termin: 0 bis 7 Tage, normal 3 Tage (A-28). |
| Verweise | Ein Schritt kann die Dauer eines anderen Prozesses übernehmen (K14 Schritt 5 = M5 Hardware). |
| Programm-Netzplan | Prozesse des Aufbaujahres werden mit ihren Abhängigkeiten verknüpft (Abschnitt 7), um die **Dauer bis zum Pilotstart** zu bestimmen. |

**Grenzen:** (1) Der Verantwortliche eines internen Schritts hat die Teamzeit **ausschließlich für diesen Prozess** (optimistisch; parallel laufende Prozesse streuen die Zeit weiter). (2) Fehlerschleifen (Nacharbeit, Wiederholung) sind nur dort modelliert, wo ein eigener Weg beschrieben ist. (3) Kundenreaktionszeiten (A-32) und Partnerzeiten (A-29, A-30, A-31, A-35) sind Annahmen. (4) Minimum, normal und Maximum bilden **drei Szenarien**, keine Verteilung; ein Simulationslauf (Monte Carlo) ist erst sinnvoll, wenn Pilotdaten vorliegen.

## 3 Datenbasis: echte Daten und Annahmen
Belegte Zeiten (Q) und ihre Fundstellen: `recherche/durchlaufzeiten-quellen.md`. Verwendete belegte Werte: Stripe (Abwicklung 7 Kalendertage zu Beginn und 3 Werktage danach, SEPA 6 Werktage, erste Auszahlung 7 bis 14 Tage, manuelle Auszahlung 1 bis 4 Werktage), Apple (mindestens 50 % der Prüfungen unter 24 Stunden, 90 % unter 48 Stunden), Google Play (bis 7 Tage; 14 Tage Test bei neuen persönlichen Konten), gesetzliche Fristen (DSGVO ein Monat und 72 Stunden, § 355 BGB, § 14 VVG, § 42 MarkenG, § 18 UStG, SEPA-Rückgabefristen), außerdem sekundär: GmbH-Gründung (4 bis 8 Wochen), Markeneintragung (3 bis 8 Monate), Elektronikprototyp (2 bis 3 Wochen Teilebeschaffung, etwa 1 Woche Fertigung). Beschlüsse und Repo-Regeln (B): Reservierungsdauer 30 Minuten, Git-Arbeitsmodell, Onboarding-Anleitung.

| Prozess | Schritte | belegt (Q) | sekundär (S) | Beschluss/Repo (B) | Annahme (A) | Verweis |
|---|---|---|---|---|---|---|
| M1 Strategie- und Zielsteuerung | 7 | 0 | 0 | 0 | 7 | 0 |
| M2 Planung, Budget und Finanzcontrolling | 7 | 0 | 0 | 0 | 7 | 0 |
| M3 Qualitätsmanagement und kontinuierliche Verbesserung | 9 | 0 | 0 | 0 | 9 | 0 |
| M4 Risiko- und Compliance-Management | 8 | 0 | 0 | 0 | 8 | 0 |
| M5 Partnerauswahl und Onboarding in die Prozesse | 15 | 0 | 0 | 0 | 15 | 0 |
| M6 Partner-Monitoring, Audit und Eskalation | 14 | 0 | 0 | 0 | 14 | 0 |
| M7 Partnerwechsel und Exit | 9 | 1 | 0 | 0 | 8 | 0 |
| K1 Anbieter-Akquise | 8 | 0 | 0 | 0 | 8 | 0 |
| K2 Anbieter-Onboarding und Gadget-Lieferung | 15 | 0 | 0 | 0 | 15 | 0 |
| K3 Fahrer-Onboarding | 6 | 0 | 0 | 0 | 6 | 0 |
| K4 Reservierung und Ladevorgang | 10 | 0 | 0 | 2 | 8 | 0 |
| K5 Nichtnutzung und Reservierungsgebühr | 8 | 0 | 0 | 1 | 7 | 0 |
| K6 Abrechnung, Zahlung und Auszahlung | 11 | 4 | 0 | 0 | 7 | 0 |
| K7 Support und Störungsmanagement | 11 | 0 | 0 | 0 | 11 | 0 |
| K8 Schaden und Versicherung | 11 | 1 | 0 | 0 | 10 | 0 |
| K9 Reklamation, Streitfall und Rückbuchung | 11 | 1 | 0 | 0 | 10 | 0 |
| K10 Gadget-Rückgabe und Pfanderstattung | 13 | 0 | 0 | 0 | 13 | 0 |
| K11 Gadget-Austausch bei Defekt | 13 | 0 | 0 | 0 | 13 | 0 |
| K12 Kompatibilitätsliste und Hersteller-Profile pflegen | 7 | 0 | 0 | 0 | 7 | 0 |
| K13 App-Entwicklung und Release | 12 | 3 | 0 | 0 | 9 | 0 |
| K14 Gadget-Entwicklung, Zulassung und Erstserie | 17 | 0 | 1 | 0 | 15 | 1 |
| K15 Gadget-Nachbestellung und Wareneingang | 8 | 0 | 0 | 0 | 8 | 0 |
| K16 Marketing- und Kommunikationskampagne | 10 | 0 | 0 | 0 | 10 | 0 |
| U1 Gründung und Rechtsform | 14 | 1 | 3 | 0 | 10 | 0 |
| U2 Marke und Kennzeichen | 9 | 1 | 1 | 0 | 7 | 0 |
| U3 Verträge und AGB | 8 | 1 | 0 | 0 | 7 | 0 |
| U4 Regulatorische Anmeldungen | 9 | 0 | 0 | 0 | 9 | 0 |
| U5 Buchhaltung und Steuern | 7 | 1 | 0 | 0 | 6 | 0 |
| U6 Förderung und Finanzierung | 9 | 0 | 0 | 0 | 9 | 0 |
| U7 Datenschutzanfragen und Datenpannen | 11 | 3 | 0 | 0 | 8 | 0 |
| U8 IT-Betrieb und Sicherheit | 10 | 0 | 0 | 0 | 10 | 0 |
| U9 Teamarbeit: Dokumentenänderung | 13 | 0 | 0 | 10 | 3 | 0 |
| U10 Preis- und Konditionsänderung | 8 | 0 | 0 | 0 | 8 | 0 |
| **Summe** | **338** | **17** | **5** | **13** | **302** | **1** |

**Neue Annahmen (A-27 bis A-37, im Glossar als „offen/Annahme“ angelegt):** A-27 interner Arbeitsaufwand je Schritt in Stunden; A-28 Teamverfügbarkeit (10 / 7,5 / 5 Stunden je Woche) und Gruppentermin (0 bis 7 Tage); A-29 Reaktions- und Lieferzeiten der Partner (Agentur, Fertiger, Fulfillment, Versicherer, Kanzlei, Steuerberatung, Zahlungs-KYC); A-30 Paketlaufzeiten (Hinweg 1 / 2 / 3, Rückweg 2 / 3 / 5 Werktage); A-31 Zeiten von Behörden, Prüfstellen, Notar und Förderstellen ohne belegte Zahl; A-32 Kundenreaktionszeiten (Anbieter und Fahrer); A-33 Auszahlungsrhythmus (Annahme: monatlich); A-34 Ladedauer (10 / 20 kWh bei 11 kW sowie halbe Leistung, aus A-16 und A-20: 0,9 / 1,8 / 3,6 Stunden); A-35 Entwicklungs-, Fertigungs- und Testzeiten (App, Gadget, Feldtest); A-36 Dauer des Aufbaus der Anbieter-Basis bis zur Mindestzahl (A-06): 60 / 120 / 240 Kalendertage; A-37 SLA-Vorschläge für Partner (05e).

## 4 Ergebnis je Prozess und Variante
Ideal: Arbeitstage ohne Teamengpass. Realistisch: Kalendertage mit Teamengpass (A-28). Jede Zeile gibt die Szenarien minimal / normal / maximal an. „Engpass“ ist der Schritt mit dem größten Beitrag auf dem kritischen Pfad (normal, realistisch).

| Prozess | Variante | Ideal in Arbeitstagen (min / normal / max) | Realistisch in Kalendertagen (min / normal / max) | Streckung (normal) | Engpass im kritischen Pfad (normal) |
|---|---|---|---|---|---|
| M1 Strategie- und Zielsteuerung | Standard | 1,6 Tage / 5,9 Tage / 12,9 Tage | 6,9 Tage / 22 Tage / 58 Tage | 3,7× | Schritt 1: Kennzahlen und Annahmen auswerten (5,6 Tage) |
| M2 Planung, Budget und Finanzcontrolling | Standard | 1,2 Tage / 4,1 Tage / 8,1 Tage | 6,3 Tage / 17,1 Tage / 41 Tage | 4,2× | Schritt 1: Ist-Zahlen erfassen (Zahlung, Kosten, Teamzeit) (4,7 Tage) |
| M3 Qualitätsmanagement und kontinuierliche Verbesserung | Standard | 6,7 Tage / 13,5 Tage / 26 Tage | 16,1 Tage / 39 Tage / 95 Tage (3,1 Mon.) | 2,9× | Schritt 8: Beobachtungszeitraum bis zur Wirksamkeitsprüfung (14,0 Tage) |
| M4 Risiko- und Compliance-Management | Intern | 17 h / 3,4 Tage / 6,9 Tage | 3,6 Tage / 11,5 Tage / 27 Tage | 3,4× | Schritt 1: Risikoinventur aktualisieren (4,7 Tage) |
| M4 Risiko- und Compliance-Management | Mit externer Rechtsprüfung | 4,0 Tage / 10,9 Tage / 23 Tage | 9,2 Tage / 25 Tage / 59 Tage | 2,3× | Schritt 7: Externe Rechtsprüfung (9,8 Tage) |
| M5 Partnerauswahl und Onboarding in die Prozesse | Technik (Agentur, Hosting) | 11,0 Tage / 27 Tage / 57 Tage | 32 Tage / 85 Tage (2,8 Mon.) / 228 Tage (7,5 Mon.) | 3,1× | Schritt 6b: Referenz, Muster oder Sandbox-Test (11,2 Tage) |
| M5 Partnerauswahl und Onboarding in die Prozesse | Hardware (Fertiger, Prüfstelle) | 13,5 Tage / 31 Tage / 64 Tage (2,1 Mon.) | 38 Tage / 96 Tage (3,2 Mon.) / 258 Tage (8,5 Mon.) | 3,1× | Schritt 6b: Referenz, Muster oder Sandbox-Test (18,7 Tage) |
| M5 Partnerauswahl und Onboarding in die Prozesse | Abwicklung (Zahlung, Fulfillment, Versicherer) | 13,3 Tage / 32 Tage / 68 Tage (2,2 Mon.) | 32 Tage / 83 Tage (2,7 Mon.) / 217 Tage (7,1 Mon.) | 2,6× | Schritt 7: Vertrag und SLA verhandeln (11,2 Tage) |
| M5 Partnerauswahl und Onboarding in die Prozesse | Vertrieb/Service (Installateur, Stadtwerk, Hausverwaltung) | 12,7 Tage / 29 Tage / 60 Tage (2,0 Mon.) | 33 Tage / 82 Tage (2,7 Mon.) / 213 Tage (7,0 Mon.) | 2,8× | Schritt 4: Wartezeit auf Angebote (14,0 Tage) |
| M5 Partnerauswahl und Onboarding in die Prozesse | Beratung (Kanzlei, Steuer, Datenschutz) | 9,2 Tage / 23 Tage / 48 Tage | 26 Tage / 68 Tage (2,2 Mon.) / 177 Tage (5,8 Mon.) | 2,9× | Schritt 7: Vertrag und SLA verhandeln (11,2 Tage) |
| M6 Partner-Monitoring, Audit und Eskalation | Regelreview | 2,7 Tage / 6,1 Tage / 11,7 Tage | 5,8 Tage / 14,5 Tage / 32 Tage | 2,4× | Schritt 3: Termin mit Partner abstimmen (7,0 Tage) |
| M6 Partner-Monitoring, Audit und Eskalation | Abweichung mit Eskalation | 13,2 Tage / 31 Tage / 61 Tage (2,0 Mon.) | 23 Tage / 55 Tage / 120 Tage (4,0 Mon.) | 1,8× | Schritt 6: Umsetzungsfrist des Partners (30 Tage) |
| M6 Partner-Monitoring, Audit und Eskalation | Jahresaudit vor Ort | 16,5 Tage / 34 Tage / 68 Tage (2,2 Mon.) | 29 Tage / 65 Tage (2,2 Mon.) / 143 Tage (4,7 Mon.) | 1,9× | Schritt 14: Frist zur Behebung der Abweichungen (30 Tage) |
| M7 Partnerwechsel und Exit | Geplant (mit Frist) | 12,6 Tage / 28 Tage / 77 Tage (2,5 Mon.) | 20 Tage / 46 Tage / 131 Tage (4,3 Mon.) | 1,7× | Schritt 4: Kündigungsfrist und Übergangszeit (30 Tage) |
| M7 Partnerwechsel und Exit | Notfall (Partnerausfall) | 2,9 Tage / 6,8 Tage / 18,4 Tage | 7,7 Tage / 21 Tage / 60 Tage (2,0 Mon.) | 3,0× | Schritt 3: Ersatzpartner suchen und beauftragen (Kurzverfahren nach M5) (11,2 Tage) |
| K1 Anbieter-Akquise | Direktansprache | 2,3 Tage / 7,5 Tage / 21 Tage | 4,1 Tage / 12,6 Tage / 34 Tage | 1,7× | Schritt 4: Bedenkzeit des Interessenten (7,0 Tage) |
| K1 Anbieter-Akquise | Partnerempfehlung | 3,3 Tage / 10,4 Tage / 27 Tage | 5,3 Tage / 16,3 Tage / 43 Tage | 1,6× | Schritt 4: Bedenkzeit des Interessenten (7,0 Tage) |
| K1 Anbieter-Akquise | Online oder Empfehlung | 2,3 Tage / 7,4 Tage / 20 Tage | 3,8 Tage / 11,9 Tage / 32 Tage | 1,6× | Schritt 4: Bedenkzeit des Interessenten (7,0 Tage) |
| K2 Anbieter-Onboarding und Gadget-Lieferung | A Selbstinstallation (offene Schnittstelle) | 1,6 Tage / 4,6 Tage / 10,4 Tage | 2,3 Tage / 6,7 Tage / 16,3 Tage | 1,5× | Schritt 7: Versand und Zustellung (2,8 Tage) |
| K2 Anbieter-Onboarding und Gadget-Lieferung | B Schnittstelle beim Hersteller freischalten lassen | 2,1 Tage / 5,1 Tage / 10,4 Tage | 3,0 Tage / 7,5 Tage / 16,3 Tage | 1,5× | Schritt 8b: Schnittstelle beim Wallbox-Hersteller freischalten lassen (parallel zu 5 bis 7) (7,0 Tage) |
| K2 Anbieter-Onboarding und Gadget-Lieferung | C Einbau durch Elektriker (Zähler im Stromkreis) | 4,6 Tage / 11,1 Tage / 20 Tage | 6,5 Tage / 15,9 Tage / 30 Tage | 1,4× | Schritt 8c: Elektriker-Termin und Einbau (11,2 Tage) |
| K3 Fahrer-Onboarding | Karte | 15 min / 30 min / 1,5 h | 15 min / 30 min / 1,5 h | 1,0× | Schritt 3: Zahlungsmittel hinterlegen (Karte mit 3-D-Secure) (6 min) |
| K3 Fahrer-Onboarding | SEPA-Lastschrift | 18 min / 36 min / 1,5 h | 18 min / 36 min / 1,5 h | 1,0× | Schritt 3b: SEPA-Mandat erteilen (12 min) |
| K4 Reservierung und Ladevorgang | Standard | 1,1 h / 2,2 h / 4,6 h | 1,1 h / 2,2 h / 4,6 h | 1,0× | Schritt 5: Ladevorgang (1,8 h) |
| K4 Reservierung und Ladevorgang | Wallbox nicht verfügbar (Alternative) | 1,2 h / 2,6 h / 5,4 h | 1,2 h / 2,6 h / 5,4 h | 1,0× | Schritt 5: Ladevorgang (1,8 h) |
| K5 Nichtnutzung und Reservierungsgebühr | Ohne Einspruch | 32 min / 34 min / 45 min | 32 min / 34 min / 45 min | 1,0× | Schritt 1: Reservierung läuft ab (30 Minuten ohne Start) (30 min) |
| K5 Nichtnutzung und Reservierungsgebühr | Mit Einspruch | 1,1 Tage / 5,4 Tage / 15,4 Tage | 1,9 Tage / 8,6 Tage / 25 Tage | 1,6× | Schritt 8: Erstattung beim Zahlungsdienstleister (4,2 Tage) |
| K6 Abrechnung, Zahlung und Auszahlung | Karte | 4,0 Tage / 15,8 Tage / 29 Tage | 5,8 Tage / 22 Tage / 42 Tage | 1,4× | Schritt 6: Warten bis zum Auszahlungstermin (Annahme: monatlich) (15,0 Tage) |
| K6 Abrechnung, Zahlung und Auszahlung | SEPA-Lastschrift | 7,0 Tage / 19,5 Tage / 42 Tage | 10,0 Tage / 28 Tage / 60 Tage (2,0 Mon.) | 1,4× | Schritt 6: Warten bis zum Auszahlungstermin (Annahme: monatlich) (15,0 Tage) |
| K6 Abrechnung, Zahlung und Auszahlung | Erste Auszahlung eines neuen Anbieters | 6,0 Tage / 20 Tage / 36 Tage | 8,6 Tage / 29 Tage / 52 Tage | 1,4× | Schritt 6: Warten bis zum Auszahlungstermin (Annahme: monatlich) (15,0 Tage) |
| K7 Support und Störungsmanagement | Standardanfrage | 2,9 h / 23 h / 2,6 Tage | 16 h / 2,7 Tage / 8,1 Tage | 2,9× | Schritt 6b: Nutzer bestätigt oder reagiert (1,0 Tage) |
| K7 Support und Störungsmanagement | Technische Störung | 4,1 h / 1,1 Tage / 3,0 Tage | 23 h / 3,9 Tage / 13,0 Tage | 3,5× | Schritt 4t: Ferndiagnose (Logs, Firmware, Verbindung) (1,4 Tage) |
| K7 Support und Störungsmanagement | Notfall (Sicherheit, Wallbox blockiert) | 2,5 h / 23 h / 2,7 Tage | 12 h / 2,3 Tage / 6,9 Tage | 2,5× | Schritt 6b: Nutzer bestätigt oder reagiert (1,0 Tage) |
| K8 Schaden und Versicherung | Bagatellschaden (Kulanz) | 1,4 Tage / 3,8 Tage / 6,7 Tage | 3,7 Tage / 10,3 Tage / 25 Tage | 2,7× | Schritt 5b: Auszahlung über den Zahlungsdienstleister (4,2 Tage) |
| K8 Schaden und Versicherung | Versicherungsfall | 8,5 Tage / 20,0 Tage / 38 Tage | 13,8 Tage / 34 Tage / 70 Tage (2,3 Mon.) | 1,7× | Schritt 7: Prüfung durch den Versicherer (Obergrenze: ein Monat, danach Abschlagsanspruch) (16,8 Tage) |
| K9 Reklamation, Streitfall und Rückbuchung | Streit Fahrer/Anbieter | 1,9 Tage / 5,5 Tage / 10,6 Tage | 3,3 Tage / 9,5 Tage / 21 Tage | 1,7× | Schritt 5: Ausgleich, Erstattung oder Provisionsanpassung (4,2 Tage) |
| K9 Reklamation, Streitfall und Rückbuchung | Rücklastschrift (SEPA) | 3,3 Tage / 6,5 Tage / 11,0 Tage | 5,6 Tage / 12,1 Tage / 25 Tage | 1,9× | Schritt 5b: Erneuter Einzug, Mahnung oder Abschreibung (8,4 Tage) |
| K9 Reklamation, Streitfall und Rückbuchung | Kartenrückbuchung | 10,2 Tage / 20 Tage / 41 Tage | 15,2 Tage / 31 Tage / 64 Tage (2,1 Mon.) | 1,5× | Schritt 4c: Entscheidung des Kartenanbieters (28 Tage) |
| K10 Gadget-Rückgabe und Pfanderstattung | Rückgabe ohne Mangel | 6,3 Tage / 14,6 Tage / 33 Tage | 8,9 Tage / 21 Tage / 48 Tage | 1,4× | Schritt 9: Gutschrift beim Zahlungsdienstleister (7,0 Tage) |
| K10 Gadget-Rückgabe und Pfanderstattung | Rückgabe mit Defekt oder Schaden | 6,3 Tage / 17,0 Tage / 44 Tage | 9,4 Tage / 26 Tage / 67 Tage (2,2 Mon.) | 1,5× | Schritt 9: Gutschrift beim Zahlungsdienstleister (7,0 Tage) |
| K11 Gadget-Austausch bei Defekt | Fernlösung (Firmware) | 4,1 h / 9,8 h / 1,1 Tage | 23 h / 3,0 Tage / 11,9 Tage | 7,4× | Schritt 2: Ferndiagnose und Log-Analyse (1,4 Tage) |
| K11 Gadget-Austausch bei Defekt | Vorab-Austausch | 10,0 Tage / 24 Tage / 50 Tage | 14,4 Tage / 35 Tage / 77 Tage (2,5 Mon.) | 1,5× | Schritt 8: Fehlerursache, Garantiefall mit dem Fertiger (Gewährleistung, Q-11: zwei Jahre ab Ablieferung) (21 Tage) |
| K11 Gadget-Austausch bei Defekt | Austausch nach Rücksendung | 8,8 Tage / 24 Tage / 49 Tage | 12,8 Tage / 35 Tage / 75 Tage (2,5 Mon.) | 1,5× | Schritt 8: Fehlerursache, Garantiefall mit dem Fertiger (Gewährleistung, Q-11: zwei Jahre ab Ablieferung) (21 Tage) |
| K12 Kompatibilitätsliste und Hersteller-Profile pflegen | Modell mit offener Schnittstelle | 6,1 Tage / 12,2 Tage / 29 Tage | 13,1 Tage / 30 Tage / 84 Tage (2,8 Mon.) | 2,5× | Schritt 5: Profil entwickeln (Firmware und Backend) (14,0 Tage) |
| K12 Kompatibilitätsliste und Hersteller-Profile pflegen | Modell mit Herstelleranfrage | 9,1 Tage / 19,2 Tage / 49 Tage | 17,3 Tage / 40 Tage / 112 Tage (3,7 Mon.) | 2,1× | Schritt 5: Profil entwickeln (Firmware und Backend) (14,0 Tage) |
| K13 App-Entwicklung und Release | Funktion (Sprint) | 12,7 Tage / 26 Tage / 54 Tage | 25 Tage / 56 Tage / 137 Tage (4,5 Mon.) | 2,2× | Schritt 4: Entwicklung (28 Tage) |
| K13 App-Entwicklung und Release | Hotfix | 2,9 Tage / 6,4 Tage / 15,1 Tage | 7,3 Tage / 18,5 Tage / 51 Tage | 2,9× | Schritt 1: Anforderung erfassen und priorisieren (3,7 Tage) |
| K13 App-Entwicklung und Release | Erstveröffentlichung (MVP) | 43 Tage / 75 Tage (2,5 Mon.) / 140 Tage (4,6 Mon.) | 68 Tage (2,2 Mon.) / 130 Tage (4,3 Mon.) / 273 Tage (9,0 Mon.) | 1,7× | Schritt 4: Entwicklung (84 Tage (2,8 Mon.)) |
| K14 Gadget-Entwicklung, Zulassung und Erstserie | Option A (Software-Anbindung) | 137 Tage (4,5 Mon.) / 275 Tage (9,1 Mon.) / 539 Tage (17,7 Mon.) | 217 Tage (7,1 Mon.) / 457 Tage (15,0 Mon.) / 981 Tage (32,3 Mon.) | 1,7× | Schritt 6: Design und Entwicklung (Hardware, Firmware, Messlogik) (112 Tage (3,7 Mon.)) |
| K14 Gadget-Entwicklung, Zulassung und Erstserie | Option B (Zähler im Stromkreis) | 162 Tage (5,3 Mon.) / 312 Tage (10,3 Mon.) / 589 Tage (19,4 Mon.) | 252 Tage (8,3 Mon.) / 508 Tage (16,7 Mon.) / 1051 Tage (34,6 Mon.) | 1,6× | Schritt 6: Design und Entwicklung (Hardware, Firmware, Messlogik) (154 Tage (5,1 Mon.)) |
| K15 Gadget-Nachbestellung und Wareneingang | Regelnachbestellung | 24 Tage / 38 Tage / 64 Tage (2,1 Mon.) | 35 Tage / 56 Tage / 99 Tage (3,3 Mon.) | 1,5× | Schritt 4: Fertigung (42 Tage) |
| K15 Gadget-Nachbestellung und Wareneingang | Eilbestellung | 14,3 Tage / 23 Tage / 39 Tage | 21 Tage / 35 Tage / 64 Tage (2,1 Mon.) | 1,5× | Schritt 4: Fertigung (21 Tage) |
| K16 Marketing- und Kommunikationskampagne | Online (Social, Stores) | 6,7 Tage / 15,5 Tage / 32 Tage | 16,1 Tage / 41 Tage / 108 Tage (3,5 Mon.) | 2,7× | Schritt 7: Laufzeit und Wirkung beobachten (14,0 Tage) |
| K16 Marketing- und Kommunikationskampagne | Print und Vor-Ort-Material | 9,9 Tage / 23 Tage / 47 Tage | 22 Tage / 55 Tage / 139 Tage (4,6 Mon.) | 2,4× | Schritt 7: Laufzeit und Wirkung beobachten (14,0 Tage) |
| U1 Gründung und Rechtsform | Individueller Gesellschaftsvertrag (6 Gesellschafter) | 16,5 Tage / 36 Tage / 84 Tage (2,8 Mon.) | 33 Tage / 78 Tage (2,6 Mon.) / 203 Tage (6,7 Mon.) | 2,2× | Schritt 2: Gesellschaftsvertrag entwerfen oder Muster ausfüllen (18,7 Tage) |
| U1 Gründung und Rechtsform | Musterprotokoll (höchstens 3 Gesellschafter) | 13,3 Tage / 29 Tage / 70 Tage (2,3 Mon.) | 24 Tage / 56 Tage / 145 Tage (4,8 Mon.) | 1,9× | Schritt 10b: Steuernummer durch das Finanzamt (14,0 Tage) |
| U2 Marke und Kennzeichen | Wortmarke national (DPMA) | 134 Tage (4,4 Mon.) / 156 Tage (5,1 Mon.) / 257 Tage (8,5 Mon.) | 191 Tage (6,3 Mon.) / 227 Tage (7,5 Mon.) / 388 Tage (12,8 Mon.) | 1,5× | Schritt 6: Prüfung und Eintragung durch das DPMA (3 bis 4 Monate, bis 8 Monate; Schutz ab Anmeldetag) (112 Tage (3,7 Mon.)) |
| U3 Verträge und AGB | Neuerstellung | 7,4 Tage / 16,9 Tage / 34 Tage | 20 Tage / 52 Tage / 139 Tage (4,6 Mon.) | 3,1× | Schritt 2: Entwurf (22 Tage) |
| U3 Verträge und AGB | Änderung | 13,1 Tage / 30 Tage / 60 Tage (2,0 Mon.) | 23 Tage / 55 Tage / 126 Tage (4,1 Mon.) | 1,9× | Schritt 7: Neu-Einwilligung der Bestandsnutzer (30 Tage) |
| U4 Regulatorische Anmeldungen | Standard | 11,0 Tage / 29 Tage / 69 Tage (2,3 Mon.) | 19,6 Tage / 53 Tage / 136 Tage (4,5 Mon.) | 1,8× | Schritt 8: Bestätigung der Behörde (21 Tage) |
| U5 Buchhaltung und Steuern | Monat (Umsatzsteuer-Voranmeldung) | 2,5 Tage / 5,9 Tage / 9,5 Tage | 5,4 Tage / 14,0 Tage / 28 Tage | 2,4× | Schritt 3: Buchung und Vorbereitung der Voranmeldung (7,0 Tage) |
| U5 Buchhaltung und Steuern | Jahresabschluss | 15,5 Tage / 26 Tage / 46 Tage | 23 Tage / 42 Tage / 79 Tage (2,6 Mon.) | 1,6× | Schritt 3j: Bilanz und GuV erstellen (35 Tage) |
| U6 Förderung und Finanzierung | Förderantrag | 57 Tage / 114 Tage (3,7 Mon.) / 228 Tage (7,5 Mon.) | 97 Tage (3,2 Mon.) / 213 Tage (7,0 Mon.) / 498 Tage (16,4 Mon.) | 1,9× | Schritt 6: Prüfung durch Förderstelle oder Investor (inklusive Rückfragen) (84 Tage (2,8 Mon.)) |
| U6 Förderung und Finanzierung | Investorenrunde | 47 Tage / 99 Tage (3,2 Mon.) / 198 Tage (6,5 Mon.) | 80 Tage (2,6 Mon.) / 184 Tage (6,1 Mon.) / 434 Tage (14,3 Mon.) | 1,9× | Schritt 6: Prüfung durch Förderstelle oder Investor (inklusive Rückfragen) (63 Tage (2,1 Mon.)) |
| U7 Datenschutzanfragen und Datenpannen | Auskunfts- oder Löschanfrage | 1,1 Tage / 3,2 Tage / 7,5 Tage | 2,1 Tage / 6,1 Tage / 15,4 Tage | 1,9× | Schritt 2b: Auftragsverarbeiter liefern zu (Unterstützungspflicht) (4,2 Tage) |
| U7 Datenschutzanfragen und Datenpannen | Datenpanne | 20 h / 1,8 Tage / 4,2 Tage | 4,3 Tage / 11,5 Tage / 35 Tage | 6,3× | Schritt 10: Ursachen und Maßnahmen (→ M3) (7,5 Tage) |
| U8 IT-Betrieb und Sicherheit | Update (Patch) | 1,4 Tage / 3,1 Tage / 9,2 Tage | 2,1 Tage / 4,9 Tage / 14,2 Tage | 1,6× | Schritt 3: Test auf Staging (2,8 Tage) |
| U8 IT-Betrieb und Sicherheit | Störung (Incident) | 12 h / 1,5 Tage / 4,2 Tage | 1,8 Tage / 5,2 Tage / 15,6 Tage | 3,4× | Schritt 10: Nachbereitung (Post-Mortem, → M3) (3,7 Tage) |
| U9 Teamarbeit: Dokumentenänderung | Dokumentenänderung per Pull Request | 18 h / 2,5 Tage / 6,2 Tage | 2,7 Tage / 9,8 Tage / 34 Tage | 4,0× | Schritt 2: Änderung erarbeiten (5,6 Tage) |
| U9 Teamarbeit: Dokumentenänderung | Neues Teammitglied (Onboarding) | 11 h / 1,7 Tage / 4,1 Tage | 1,2 Tage / 3,8 Tage / 10,5 Tage | 2,3× | Schritt 11: Wartezeit auf Freigabe des Probe-PR (2,0 Tage) |
| U10 Preis- und Konditionsänderung | Standard | 24 Tage / 41 Tage / 86 Tage (2,8 Mon.) | 38 Tage / 70 Tage (2,3 Mon.) / 159 Tage (5,2 Mon.) | 1,7× | Schritt 7: Wirkung beobachten und prüfen (→ M3) (28 Tage) |

![Durchlaufzeiten je Prozess](../praesentation/grafiken/prozess-durchlaufzeiten.png)

*Logarithmische Zeitachse. Balken = realistisch, normal; Linie = minimal bis maximal; Raute = ideal (normal). Es ist je Prozess die erste Variante gezeigt.*

## 5 Streckung durch die Teamzeit (Sensitivität)
Wie ändert sich die realistische Durchlaufzeit (normal), wenn die Teamverfügbarkeit je Person von 5 auf 40 Stunden je Woche steigt? Externe Schritte und Fristen bleiben gleich.

| Prozess | 5 h/Woche | 7,5 h/Woche (Basis) | 10 h/Woche | 20 h/Woche | 40 h/Woche (Vollzeit) |
|---|---|---|---|---|---|
| K7 Support, Standardanfrage: Erstantwort (Schritt 3) | 8,5 h | 5,7 h | 4,3 h | 2,2 h | 1,1 h |
| K7 Support, Standardanfrage: gesamt | 3,6 Tage | 2,7 Tage | 2,3 Tage | 1,7 Tage | 1,3 Tage |
| U5 Umsatzsteuer-Voranmeldung abgegeben (Schritt 5) | 17,5 Tage | 14,0 Tage | 12,2 Tage | 9,6 Tage | 8,3 Tage |
| M2 Monatsplanung: gesamt | 24 Tage | 17,1 Tage | 13,6 Tage | 8,3 Tage | 5,7 Tage |
| U9 Dokumentenänderung per Pull Request: gesamt | 13,8 Tage | 9,8 Tage | 7,9 Tage | 4,9 Tage | 3,5 Tage |
| K13 Hotfix bis Release: gesamt | 24 Tage | 18,5 Tage | 15,6 Tage | 11,2 Tage | 9,0 Tage |
| K14 Gadget bis Erstserie (Option A): gesamt | 501 Tage (16,5 Mon.) | 457 Tage (15,0 Mon.) | 435 Tage (14,3 Mon.) | 402 Tage (13,2 Mon.) | 385 Tage (12,7 Mon.) |
| U1 Gründung (6 Gesellschafter): gesamt | 94 Tage (3,1 Mon.) | 78 Tage (2,6 Mon.) | 69 Tage (2,3 Mon.) | 57 Tage | 50 Tage |

**Lesart:** Wo Prozesse überwiegend aus internen Schritten bestehen (Support, Monatsplanung, Dokumentenänderung), verkürzt zusätzliche Teamzeit die Durchlaufzeit stark; bei Prozessen mit Partner- und Behördenzeiten (Gadget, Gründung) kaum. **Folge:** Zusätzliche Kapazität lohnt sich zuerst im Support und in der Finanzsteuerung, nicht in der Hardwareentwicklung, deren Zeit an Partnern und Zulassungen hängt.

## 6 Prüfung gegen gesetzliche und vertragliche Fristen
Gesetzliche Fristen sind Obergrenzen. Verglichen werden die Durchlaufzeiten (minimal / normal / maximal) mit der Frist.

| Vorgang | Frist (Quelle) | Durchlaufzeit realistisch (min / normal / max) | Frist in Tagen | Ergebnis |
|---|---|---|---|---|
| Meldung einer Datenpanne an die Aufsichtsbehörde (Schritt 8) | 72 Stunden (Q-06) | 2,0 h / 8,0 h / 1,2 Tage | 3,0 Tage | auch im ungünstigen Fall eingehalten |
| Antwort auf eine Auskunfts- oder Löschanfrage (gesamter Prozess) | ein Monat (Q-05) | 2,1 Tage / 6,1 Tage / 15,4 Tage | 30 Tage | auch im ungünstigen Fall eingehalten |
| Umsatzsteuer-Voranmeldung abgegeben (Schritt 5, ab Monatsende) | 10. Tag nach Ablauf des Zeitraums (Q-13) | 5,4 Tage / 14,0 Tage / 28 Tage | 10,0 Tage | **im Normalfall verfehlt**: Prozess früher starten oder straffen |
| Prüfung durch den Versicherer (Schritt 7, ab Schadenanzeige) | ein Monat, danach Abschlagsanspruch (Q-09) | 7,0 Tage / 16,8 Tage / 31 Tage | 30 Tage | im Normalfall eingehalten, im ungünstigen Fall **nicht** |
| Lastschrift-Vorankündigung (Schritt 3b) | mindestens 14 Tage, kürzer vereinbar (Q-08) | 1 min / 1,0 Tage / 14,0 Tage | 14,0 Tage | auch im ungünstigen Fall eingehalten |

**Folge für die Planung:** Die Voranmeldung muss vor Monatsende vorbereitet werden (Belege laufend sammeln, Daten schon am Monatsletzten an die Steuerberatung geben); die Dauerfristverlängerung ist im Gesetzestext nur als Verordnungsermächtigung angelegt (Q-13) und wird mit der Steuerberatung geklärt. Alle Fristen zur Datenpanne und Auskunft sind erreichbar, **wenn** Bereitschaft (A-28) und Zuarbeit der Auftragsverarbeiter (Q-14) vertraglich gesichert sind.

## 7 Programm-Netzplan: Dauer bis zum Pilotstart
Das Aufbaujahr verknüpft die Prozesse des Aufbaus zu einem Netzplan. Die Dauern stammen aus den Prozessberechnungen (Abschnitt 4); Teilprozesse werden an der Stelle geteilt, an der eine Voraussetzung (Gründung, Partnerwahl) eintreten muss. **Annahme:** Verträge mit Partnern werden erst nach der Eintragung der Gesellschaft unterzeichnet (Q-12: Die Gesellschaft entsteht erst mit der Eintragung; wer vorher handelt, haftet persönlich). Anbieter werden vor dem ersten Gadget gewonnen (Warteliste, A-36); die Aktivierung der Mindestzahl erfolgt parallel (K2).

| Knoten | Arbeitspaket | Start (normal) | Dauer (normal) | Ende (normal) | Vorgänger |
|---|---|---|---|---|---|
| A | Gründung und Rechtsform (U1) | Tag 0 | 78 Tage (2,6 Mon.) | Tag 78 | – |
| B | Marke angemeldet (U2, bis Anmeldung) | Tag 0 | 23 Tage | Tag 23 | – |
| C | Gadget: Konzept, Eichamt-Auskunft, Partnerwahl (K14, Schritte 1 bis 5) | Tag 0 | 156 Tage (5,1 Mon.) | Tag 156 | – |
| D | Gadget: Entwicklung bis Erstserie (K14, Schritte 6 bis 15) | Tag 156 | 300 Tage (9,9 Mon.) | Tag 457 | C, A |
| E | Zahlung, Fulfillment, Versicherer: Auswahl (M5 Abwicklung, Schritte 1 bis 6b) | Tag 0 | 38 Tage | Tag 38 | – |
| F | Zahlung, Fulfillment, Versicherer: Vertrag und Onboarding (M5, Schritte 7 bis 12) | Tag 78 | 46 Tage | Tag 123 | E, A |
| G | App: Partnerwahl Agentur und Hosting (M5 Technik, Schritte 1 bis 6b) | Tag 0 | 42 Tage | Tag 42 | – |
| H | App: Vertrag und Onboarding Agentur (M5 Technik, Schritte 7 bis 12) | Tag 78 | 43 Tage | Tag 121 | G, A |
| I | App: Anforderungen und Spezifikation (K13 MVP, Schritte 1 bis 3) | Tag 0 | 11,2 Tage | Tag 11 | – |
| J | App: Entwicklung, Test, Store-Freigabe (K13 MVP, Schritte 4 bis 10) | Tag 121 | 119 Tage (3,9 Mon.) | Tag 239 | H, I |
| K | Verträge und AGB neu (U3) | Tag 123 | 52 Tage | Tag 176 | F |
| L | Regulatorische Anmeldungen (U4) | Tag 156 | 53 Tage | Tag 209 | C, A |
| M | Kompatibilitätsliste und Profile (K12) | Tag 156 | 30 Tage | Tag 187 | C, H |
| N | Anbieter-Basis aufbauen (Annahme A-36, Warteliste) | Tag 23 | 120 Tage (3,9 Mon.) | Tag 143 | B |
| O | Onboarding der ersten Anbieter (K2, Variante A) | Tag 457 | 6,7 Tage | Tag 463 | D, N, K, L, F |
| P | Pilotstart | Tag 463 | 0 | Tag 463 | J, O, M |

| Szenario | Ideal in Arbeitstagen | Realistisch in Kalendertagen | Pilotstart bei Aufbaubeginn 01.12.2026 |
|---|---|---|---|
| Minimal | 139 Tage (4,6 Mon.) | 220 Tage (7,2 Mon.) | Jul 2027 |
| Normal | 280 Tage (9,2 Mon.) | 463 Tage (15,2 Mon.) | Mär 2028 |
| Maximal | 549 Tage (18,1 Mon.) | 997 Tage (32,8 Mon.) | Aug 2029 |

![Programm-Netzplan bis zum Pilotstart](../praesentation/grafiken/prozess-netzplan.png)

**Kritischer Pfad (normal):** C → D → O → P.

Kritischer Weg in **C** (Gadget: Konzept, Eichamt-Auskunft, Partnerwahl (K14, Schritte 1 bis 5)):

| Schritt | Beitrag zur Durchlaufzeit (realistisch, normal) |
|---|---|
| 1 Anforderungen und Machbarkeit festlegen (T-1 bis T-9) | 14,9 Tage |
| 2 Schriftliche Auskunft der Eichbehörde (Gate N-2) | 42 Tage |
| 4a Warten bis zum Gruppentermin | 3,0 Tage |
| 4b Entscheidung Option A oder B und Gadget-Konzept | 3,0 h |
| 5 Auswahl Entwicklungs- und Fertigungspartner (→ M5 Hardware) | 96 Tage (3,2 Mon.) |

Kritischer Weg in **D** (Gadget: Entwicklung bis Erstserie (K14, Schritte 6 bis 15)):

| Schritt | Beitrag zur Durchlaufzeit (realistisch, normal) |
|---|---|
| 6 Design und Entwicklung (Hardware, Firmware, Messlogik) | 112 Tage (3,7 Mon.) |
| 7 Prototypen fertigen (Teile, Bestückung, Gehäuse) | 21 Tage |
| 8 Labortest und Fehlerbehebung | 14,0 Tage |
| 10 Eichrechtliche Konformitätsbewertung (Prüfstelle) | 84 Tage (2,8 Mon.) |
| 12 Freigabe Serienfertigung | 3,0 h |
| 13 Erstserie fertigen (inklusive Mindestabnahme) | 56 Tage |
| 14 Wareneingangsprüfung (Stichprobe) | 7,5 Tage |
| 15 Versand an das Fulfillment und Einlagerung | 5,6 Tage |

Kritischer Weg in **O** (Onboarding der ersten Anbieter (K2, Variante A)):

| Schritt | Beitrag zur Durchlaufzeit (realistisch, normal) |
|---|---|
| 1 Registrierung in der App (Konto, E-Mail-Bestätigung) | 12 min |
| 2 Vertrag, AGB, Datenschutz akzeptieren; Wallbox-Modell angeben | 12 min |
| 4 Pfand zahlen | 6 min |
| 5 Bestellung an Fulfillment übergeben | 3 min |
| 6 Kommissionierung und Verpackung | 1,4 Tage |
| 7 Versand und Zustellung | 2,8 Tage |
| 8d Anbieter findet Zeit für die Einrichtung | 2,0 Tage |
| 9 Einrichtung (Gadget einstecken, koppeln, App-Anleitung) | 30 min |
| 10 Verbindungs- und Messtest (automatisch) | 6 min |
| 11 Prüfung durch Support (Stichprobe, bei Fehler Ferndiagnose) | 11 h |
| 12 Zeitfenster festlegen und Testladevorgang | 30 min |
| 13 Aktivierung im Radar | 3 min |

**Aussagen und Hebel (Vorschläge):**
- **Gate N-2 sofort starten:** Die Eichamt-Auskunft (Schritt K14.2, Annahme 10 / 30 / 60 Arbeitstage) und die Rechtsprüfung stehen am Anfang des kritischen Pfades. Jede Woche Verzug verschiebt den Pilotstart um eine Woche.
- **Partnersondierung vor dem Konzeptbeschluss beginnen:** Die Auswahl des Entwicklungs- und Fertigungspartners (M5 Hardware) steht im Modell hinter der Entscheidung Option A oder B und trägt rund 96 Tage bei; Marktsondierung und Angebotsanfragen (M5 Schritte 1 bis 5) können vorher laufen und verkürzen den kritischen Pfad um bis zu diesen Wert (Obergrenze, nicht berechnet).
- **Zulassung und Entwicklung überlappen lassen:** CE- und Eichrechtsprüfung nach dem Labortest anstoßen, nicht erst nach dem Feldtest (im Modell nach dem Labortest, parallel zum Feldtest).
- **Prototyp früh bestellen:** Bauteilbeschaffung ist laut Foren-Erfahrung (S-03) der größte Zeitfaktor; Bestellung der Teile schon in der Entwicklungsphase.
- **Option B** (Zähler im Stromkreis) verlängert den Weg (mehr Hardware, Elektriker); Option A bleibt der Plan für den Pilot (Beschluss).
- **Pilotstart vor Erstserie nur mit Mustern:** Ein Pilot mit wenigen handgefertigten Mustern erlaubt Feldtest und Pilot gleichzeitig; das ist eine Entscheidung der Gruppe und hängt von der Zulassungsfrage ab (Gate N-2, N-3).

## 8 Richtwerte für Zieldurchlaufzeiten
Aus den Ergebnissen lassen sich **Zielwerte** (realistisch, normal) und **Eskalationsschwellen** (realistisch, maximal) für Qualitätskennzahlen ableiten. Sie sind Vorschläge für M3 und die SLA in 05e; die Gruppe legt sie fest.

| Prozess | Variante | Zielwert (normal) | Eskalationsschwelle (maximal) |
|---|---|---|---|
| K1 Anbieter-Akquise | Direktansprache | 12,6 Tage | 34 Tage |
| K1 Anbieter-Akquise | Partnerempfehlung | 16,3 Tage | 43 Tage |
| K1 Anbieter-Akquise | Online oder Empfehlung | 11,9 Tage | 32 Tage |
| K2 Anbieter-Onboarding und Gadget-Lieferung | A Selbstinstallation (offene Schnittstelle) | 6,7 Tage | 16,3 Tage |
| K2 Anbieter-Onboarding und Gadget-Lieferung | B Schnittstelle beim Hersteller freischalten lassen | 7,5 Tage | 16,3 Tage |
| K2 Anbieter-Onboarding und Gadget-Lieferung | C Einbau durch Elektriker (Zähler im Stromkreis) | 15,9 Tage | 30 Tage |
| K3 Fahrer-Onboarding | Karte | 30 min | 1,5 h |
| K3 Fahrer-Onboarding | SEPA-Lastschrift | 36 min | 1,5 h |
| K4 Reservierung und Ladevorgang | Standard | 2,2 h | 4,6 h |
| K4 Reservierung und Ladevorgang | Wallbox nicht verfügbar (Alternative) | 2,6 h | 5,4 h |
| K5 Nichtnutzung und Reservierungsgebühr | Ohne Einspruch | 34 min | 45 min |
| K5 Nichtnutzung und Reservierungsgebühr | Mit Einspruch | 8,6 Tage | 25 Tage |
| K6 Abrechnung, Zahlung und Auszahlung | Karte | 22 Tage | 42 Tage |
| K6 Abrechnung, Zahlung und Auszahlung | SEPA-Lastschrift | 28 Tage | 60 Tage (2,0 Mon.) |
| K6 Abrechnung, Zahlung und Auszahlung | Erste Auszahlung eines neuen Anbieters | 29 Tage | 52 Tage |
| K7 Support und Störungsmanagement | Standardanfrage | 2,7 Tage | 8,1 Tage |
| K7 Support und Störungsmanagement | Technische Störung | 3,9 Tage | 13,0 Tage |
| K7 Support und Störungsmanagement | Notfall (Sicherheit, Wallbox blockiert) | 2,3 Tage | 6,9 Tage |
| K8 Schaden und Versicherung | Bagatellschaden (Kulanz) | 10,3 Tage | 25 Tage |
| K8 Schaden und Versicherung | Versicherungsfall | 34 Tage | 70 Tage (2,3 Mon.) |
| K9 Reklamation, Streitfall und Rückbuchung | Streit Fahrer/Anbieter | 9,5 Tage | 21 Tage |
| K9 Reklamation, Streitfall und Rückbuchung | Rücklastschrift (SEPA) | 12,1 Tage | 25 Tage |
| K9 Reklamation, Streitfall und Rückbuchung | Kartenrückbuchung | 31 Tage | 64 Tage (2,1 Mon.) |
| K10 Gadget-Rückgabe und Pfanderstattung | Rückgabe ohne Mangel | 21 Tage | 48 Tage |
| K10 Gadget-Rückgabe und Pfanderstattung | Rückgabe mit Defekt oder Schaden | 26 Tage | 67 Tage (2,2 Mon.) |
| K11 Gadget-Austausch bei Defekt | Fernlösung (Firmware) | 3,0 Tage | 11,9 Tage |
| K11 Gadget-Austausch bei Defekt | Vorab-Austausch | 35 Tage | 77 Tage (2,5 Mon.) |
| K11 Gadget-Austausch bei Defekt | Austausch nach Rücksendung | 35 Tage | 75 Tage (2,5 Mon.) |
| K13 App-Entwicklung und Release | Funktion (Sprint) | 56 Tage | 137 Tage (4,5 Mon.) |
| K13 App-Entwicklung und Release | Hotfix | 18,5 Tage | 51 Tage |
| K13 App-Entwicklung und Release | Erstveröffentlichung (MVP) | 130 Tage (4,3 Mon.) | 273 Tage (9,0 Mon.) |
| K15 Gadget-Nachbestellung und Wareneingang | Regelnachbestellung | 56 Tage | 99 Tage (3,3 Mon.) |
| K15 Gadget-Nachbestellung und Wareneingang | Eilbestellung | 35 Tage | 64 Tage (2,1 Mon.) |
| U5 Buchhaltung und Steuern | Monat (Umsatzsteuer-Voranmeldung) | 14,0 Tage | 28 Tage |
| U5 Buchhaltung und Steuern | Jahresabschluss | 42 Tage | 79 Tage (2,6 Mon.) |
| U7 Datenschutzanfragen und Datenpannen | Auskunfts- oder Löschanfrage | 6,1 Tage | 15,4 Tage |
| U7 Datenschutzanfragen und Datenpannen | Datenpanne | 11,5 Tage | 35 Tage |
| U8 IT-Betrieb und Sicherheit | Update (Patch) | 4,9 Tage | 14,2 Tage |
| U8 IT-Betrieb und Sicherheit | Störung (Incident) | 5,2 Tage | 15,6 Tage |

## 9 Offene Punkte und nächste Schritte
1. **Angebote einholen**, damit Annahmen durch Werte ersetzt werden: Gadget-Entwicklung und Fertigung (Jannik), App-Agentur (Damian), Fulfillment und Paketdienst (Jannik), Zahlungsdienstleister (Ben), Versicherer (Ben), Kanzlei (Ben).
2. **Gate N-2:** schriftliche Auskunft des Eichamts mit Bearbeitungsdauer; **Prüfstellen für Eichrecht und CE** nach Dauer und Kosten anfragen. Damit entfällt die größte Unsicherheit im Programm.
3. **Zahlungsdienstleister wählen** und Auszahlungsrhythmus festlegen (A-33): wöchentlich statt monatlich würde die Wartezeit für Anbieter um etwa die Hälfte senken (Rechenwert: Wartezeit bis zum Termin 0 bis 7 statt 0 bis 31 Tage).
4. **Teamzeit klären:** Welche Rollen können im Pilot mehr als 5 bis 10 Stunden je Woche leisten (Abschnitt 5)? Supportzeit und Bereitschaft festlegen (K7, U7).
5. **Pilotdaten:** Nach dem Pilot jeden Prozess messen und die Annahmen A-27 bis A-36 durch Messwerte ersetzen; danach Monte-Carlo-Simulation prüfen.
6. **Pilotstart 2027:** Entscheidung der Gruppe zum Zeitziel (Beschluss I.2), da Abschnitt 7 den Termin als gefährdet zeigt; Optionen: Pilot mit Mustern, Zulassung parallel, späterer Termin.
7. **Prüfung der Quellen:** Stripe-Seite wurde nur bis Zeichen 100.000 von 140.578 gelesen; Google-Play-Testpflicht (14 Tage) gilt laut Seite für persönliche Konten, Geltung für Unternehmenskonten klären.
