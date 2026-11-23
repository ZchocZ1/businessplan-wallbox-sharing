# 5e Qualitätssicherung und Einbindung der Partner in unsere Prozesse (Entwurf)

Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-13 (`ABGABENPLAN.md`) · Verantwortlich: Ben

Grundlage: `kapitel/05c-prozesse.md` (alle Prozesse), `kapitel/05d-durchlaufzeiten.md` (Zeiten, Fristen), `kapitel/05a-ressourcen.md`, `kapitel/05b-rollen-kompetenzbereiche.md`, `kapitel/07a-kostenstruktur.md`, `Produktpolitik/Produktpolitik.md`, `recherche/durchlaufzeiten-quellen.md`. Ausgangsfrage: **Wie kann unsere Qualität dauerhaft gesichert werden, und wie werden unsere Partner in unser Ökosystem (unsere Prozesse) eingebaut?** Beantwortet wird sie **auf der Grundlage der vollständig dokumentierten Prozesse** (05c); ohne beschriebene Prozesse lässt sich weder Qualität messen noch ein Partner einbinden. Die Tabellen zu Partnern und SLA werden aus dem Prozessmodell erzeugt.

## 1 Antwort in Kürze
Qualität wird **nicht am Ende geprüft, sondern als Regelkreis betrieben** (Anlehnung an ISO 9001, Abschnitt 3):
1. **Jeder Prozess ist beschrieben** (05c): Ziel, Auslöser, Ergebnis, Verantwortlicher, Schritte, Partner, Schnittstellen. Änderungen laufen nur über Pull Request mit Review (U9).
2. **Jeder Prozess hat Kennzahl und Zielwert** (05c Steckbrief, 05d Abschnitt 8). Gemessen wird aus der Plattform automatisch und aus den Berichten der Partner.
3. **Ein fester Prüftakt** schließt den Regelkreis (Abschnitt 4): täglich Support-Queue, wöchentlich Kennzahlen, monatlich Qualitätsreview (M3), quartalsweise Partner-Review (M6) und Risikoreview (M4), jährlich Audit.
4. **Abweichung → Ursache → Maßnahme → Wirksamkeitsprüfung** (M3, Schritte 4 bis 9); Wiederholfehler lösen eine Prozessänderung aus.
5. **Partner sind in denselben Regelkreis eingebaut** (Abschnitt 5): feste Mindeststandards (P-1 bis P-15), SLA mit Werten aus den Prozessen, definierte Schnittstelle, Berichtspflicht, Auditrecht, Eskalationsweg und Exit-Plan (M5 bis M7). Ein Partner ist erst produktiv, wenn er alle Punkte der Einbindungs-Checkliste (5.6) erfüllt.
6. **Kritische Funktionen sind doppelt abgesichert** (Zahlung, Fertigung, Hosting): Exit-Plan ab Beginn, Zweitpartner ab Skalierung.

## 2 Qualitätsziele und Kennzahlen (Vorschlag)
Die Ziele leiten sich aus dem Nutzenversprechen ab (Beschluss I.3: planbar, nah, verfügbar; rundum sorglos). Zielwerte aus Zeitmessung stammen aus 05d; andere Zielwerte stehen als **Annahme** bereit und werden im Pilot gemessen (kein Wert ohne Messung).

| Nr. | Qualitätsziel | Kennzahl | Prozess | Zielwert |
|---|---|---|---|---|
| Q1 | Verlässliche Reservierung | Anteil erfolgreicher Reservierungen | K4 | im Pilot messen, Zielwert als Annahme festlegen |
| Q2 | Korrekte Abrechnung | Abrechnungsfehler je 1.000 Vorgänge | K6 | Zielwert festlegen (Eichrecht-Datenkette) |
| Q3 | Sicherheit der Nutzer und der Wallbox | Schäden je 1.000 Ladevorgänge; Erstantwort im Notfall | K8, K7 | Erstantwort Notfall ≤ 1,1 h (05d) |
| Q4 | Schneller Support | Zeit bis Erstantwort; Lösungszeit | K7 | Erstantwort Standardanfrage ≤ 5,7 h; Lösung ≤ 2,7 Tage |
| Q5 | Gadget-Qualität | Defektquote; Rückgabequote; Zeit ohne Gadget | K11, K10 | Zeit ohne Gadget (Vorab-Austausch) ≤ 35 Tage (05d); Quoten im Pilot messen |
| Q6 | Rechtssichere Abläufe | Fristen eingehalten (Datenschutz, Steuern) | U7, U5 | 100 % (siehe 05d Abschnitt 6) |
| Q7 | Zuverlässige Auszahlung | Auszahlung am vereinbarten Termin | K6 | 100 %; Wartezeit Ladeende bis Gutschrift ≤ 22 Tage (Karte, 05d) |
| Q8 | Verlässliche Partner | SLA-Erfüllung je Partner (Scorecard) | M6 | ≥ vereinbarte Quote, Zielwert als Annahme A-37 |
| Q9 | Lernende Organisation | Anteil Maßnahmen mit Wirksamkeitsnachweis; Wiederholfehler | M3 | Zielwert festlegen; Wiederholfehler fallend |

## 3 Anlehnung an ISO 9001
Die Gliederung folgt den Kapiteln der Norm (bekannte Struktur 4 bis 10; die Norm wurde **nicht im Volltext** geprüft). Es handelt sich um eine **Anlehnung, keine Zertifizierung**; ein Zertifikat ist nach dem Pilot zu prüfen (Kosten und Nutzen offen).

| ISO-Kapitel | Anforderung in Kürze | Umsetzung bei uns | Prozess / Datei |
|---|---|---|---|
| 4 Kontext der Organisation | Kontext, interessierte Parteien, Anwendungsbereich | Zielmarkt, Kunden (Fahrer, Anbieter), Wettbewerb, Partner, Behörden; Prozesslandkarte als Anwendungsbereich | 03b, 03c, 01a, 05c; M1, M4 |
| 5 Führung | Verantwortung, Qualitätspolitik, Rollen | Qualitätsziele Q1 bis Q9, Rollen R1 bis R6 mit Vertretung, Beschlüsse mit Datum | 05b, 00d; M1 |
| 6 Planung | Risiken und Chancen, Qualitätsziele, Änderungsplanung | Risikoliste, Qualitätsziele je Prozess, Kapazitätsplanung nach Teamzeit (A-05) | M4, M2; 07a |
| 7 Unterstützung | Ressourcen, Kompetenz, Bewusstsein, Kommunikation, dokumentierte Information | Teamzeit und Budget, Vertretungen, Onboarding, Git als Dokumentenlenkung (Versionen, Review), Partnerliste | 05a, 05b; U9, M5 |
| 8 Betrieb | Planung und Steuerung der Prozesse, Anforderungen, Beschaffung externer Leistungen, Freigaben | Kernprozesse K1 bis K16, Gate-Freigaben (Eichrecht, Recht, Nachfrage), Partnerauswahl nach Kriterien, Wareneingangsprüfung | K-Prozesse, M5, K14, K15 |
| 9 Bewertung der Leistung | Überwachung, Messung, Analyse, internes Audit, Managementbewertung | Prozesskennzahlen, Partner-Scorecard, Jahresaudit, monatliches und quartalsweises Review | M3, M6 |
| 10 Verbesserung | Nichtkonformität, Korrekturmaßnahmen, ständige Verbesserung | Ursachenanalyse, Maßnahmenliste mit Wirksamkeitsprüfung, Lessons Learned nach Störungen | M3, K7, K8, K9, M7 |

## 4 Regelkreis (PDCA) und Prüftakt
| Takt | Was wird geprüft | Wer | Prozess | Ergebnis |
|---|---|---|---|---|
| täglich | offene Tickets, Notfälle, Plattformstatus, Zahlungsausfälle | R3 (Support), R1 (Technik) | K7, U8 | Tickets bearbeitet, Störungen gemeldet |
| wöchentlich | Trichterzahlen (Anbieter, Fahrer), Aktivitätsquote, Reklamationen, Lieferstand Gadgets | R3, R2 | K1, K2, K15 | Kanalentscheidung, Nachbestellung |
| monatlich | Qualitätskennzahlen aller Prozesse, Abrechnung und Auszahlung, Finanzen | R6 (M3), R5 (M2) | M3, M2, K6, U5 | Maßnahmenliste, Abweichungsbericht |
| quartalsweise | Partner-Scorecards, Risiken und Rechtsänderungen, Strategie und Annahmen | R6, Gruppe | M6, M4, M1 | Partnermaßnahmen, Risikoliste, Beschlüsse |
| jährlich | Partner-Audit vor Ort, Notfallübung (Partnerausfall, Datenpanne), Qualitätspolitik, Prozessdokumentation | R6, R1, Gruppe | M6, M7, U7, M1 | Auditbericht, aktualisierte Dokumentation |
| ereignisbezogen | Schaden, Datenpanne, Rechtsänderung, Partnerausfall, Wiederholfehler | je nach Prozess | K8, U7, M4, M7, M3 | Sofortmaßnahme, Ursachenanalyse |

**Eskalationsstufen** (Vorschlag; Zeiten aus 05d):

| Stufe | Auslöser | Verantwortlich | Frist |
|---|---|---|---|
| 1 | Abweichung im Prozess (Ticket, SLA-Wert überschritten) | Prozessverantwortliche Person | bis zur Eskalationsschwelle des Prozesses (05d Abschnitt 8) |
| 2 | Schwelle überschritten oder Wiederholfehler | R6 (M3) | beim nächsten Monatsreview, bei Sicherheit sofort |
| 3 | Partner verletzt SLA mehrfach oder Sicherheitsfall | Gruppe (M6: Eskalation, Termin höchstens 7 Tage) | binnen einer Woche nach Feststellung |
| 4 | Rechtsrisiko, Datenpanne, Vertragsbruch | R6 mit Kanzlei | Meldefristen beachten (Datenpanne 72 Stunden, Q-06) |

## 5 Einbindung der Partner in unser Ökosystem
### 5.1 Ökosystem
![Ökosystem der Partner](../praesentation/grafiken/prozess-oekosystem.png)

*Die Plattform (App, Marktplatzlogik, Daten, Marke, Akquise, Steuerung) bleibt im Eigenbesitz; Partner liefern Entwicklung, Fertigung, Zahlung, Logistik, Versicherung, Vertrieb und Beratung (Make-or-Buy, `07a` Abschnitt 6). Die Kürzel an den Partnern nennen die Prozesse, in denen sie mitwirken.*

### 5.2 Partner-Lebenszyklus
Jeder Partner durchläuft dieselben Phasen; sie sind als Prozesse beschrieben (05c):

| Phase | Prozess | Inhalt | Durchlaufzeit realistisch (min / normal / max) |
|---|---|---|---|
| Auswahl, Vertrag, Onboarding: Technik (Agentur, Hosting) | M5 | Bedarf, Angebote, Scorecard, Due Diligence, Vertrag und SLA, Schnittstelle, Testlauf, Freigabe | 32 Tage / 85 Tage (2,8 Mon.) / 228 Tage (7,5 Mon.) |
| Auswahl, Vertrag, Onboarding: Hardware (Fertiger, Prüfstelle) | M5 | Bedarf, Angebote, Scorecard, Due Diligence, Vertrag und SLA, Schnittstelle, Testlauf, Freigabe | 38 Tage / 96 Tage (3,2 Mon.) / 258 Tage (8,5 Mon.) |
| Auswahl, Vertrag, Onboarding: Abwicklung (Zahlung, Fulfillment, Versicherer) | M5 | Bedarf, Angebote, Scorecard, Due Diligence, Vertrag und SLA, Schnittstelle, Testlauf, Freigabe | 32 Tage / 83 Tage (2,7 Mon.) / 217 Tage (7,1 Mon.) |
| Auswahl, Vertrag, Onboarding: Vertrieb/Service (Installateur, Stadtwerk, Hausverwaltung) | M5 | Bedarf, Angebote, Scorecard, Due Diligence, Vertrag und SLA, Schnittstelle, Testlauf, Freigabe | 33 Tage / 82 Tage (2,7 Mon.) / 213 Tage (7,0 Mon.) |
| Auswahl, Vertrag, Onboarding: Beratung (Kanzlei, Steuer, Datenschutz) | M5 | Bedarf, Angebote, Scorecard, Due Diligence, Vertrag und SLA, Schnittstelle, Testlauf, Freigabe | 26 Tage / 68 Tage (2,2 Mon.) / 177 Tage (5,8 Mon.) |
| Betrieb: Regelreview | M6 | Leistungsdaten, Scorecard, Gespräch, Maßnahmen, ggf. Eskalation oder Audit | 5,8 Tage / 14,5 Tage / 32 Tage |
| Betrieb: Abweichung mit Eskalation | M6 | Leistungsdaten, Scorecard, Gespräch, Maßnahmen, ggf. Eskalation oder Audit | 23 Tage / 55 Tage / 120 Tage (4,0 Mon.) |
| Betrieb: Jahresaudit vor Ort | M6 | Leistungsdaten, Scorecard, Gespräch, Maßnahmen, ggf. Eskalation oder Audit | 29 Tage / 65 Tage (2,2 Mon.) / 143 Tage (4,7 Mon.) |
| Wechsel: Geplant (mit Frist) | M7 | Exit-Plan, Ersatz, Migration, Löschbestätigung | 20 Tage / 46 Tage / 131 Tage (4,3 Mon.) |
| Wechsel: Notfall (Partnerausfall) | M7 | Exit-Plan, Ersatz, Migration, Löschbestätigung | 7,7 Tage / 21 Tage / 60 Tage (2,0 Mon.) |

### 5.3 Feste Partner-Standards (Mindestanforderungen)
Diese Standards gelten für **jeden** Partner und werden im Vertrag verankert (M5 Schritt 6 und 7) und im Betrieb geprüft (M6). Wo ein Standard nicht zutrifft (z. B. keine personenbezogenen Daten), wird das im Vertrag vermerkt. Beträge, Quoten und Zeiten sind **Vorschläge (Annahme A-37)**.

| Nr. | Standard | Begründung / Quelle | Nachweis | Prüfung |
|---|---|---|---|---|
| P-1 | Schriftlicher Vertrag mit Leistungsbeschreibung, SLA, Kontakt- und Eskalationsweg, Laufzeit und Kündigung | Verbindlichkeit; Eskalation in M6 | unterzeichneter Vertrag | M5 Schritt 9; jährlich |
| P-2 | Auftragsverarbeitungsvertrag nach Art. 28 DSGVO bei personenbezogenen Daten: Weisungsbindung, Vertraulichkeit, Sicherheitsmaßnahmen, Unterstützung bei Betroffenenrechten und Meldepflichten, Löschung oder Rückgabe, Audits | Q-14 | Vertrag, Maßnahmenbeschreibung | M5 Schritt 6; M6 Audit |
| P-3 | Datenhaltung in der EU | Beschluss E-4 (`05a`) | Vertragsklausel, Standortnachweis | M5 Schritt 6 |
| P-4 | Unterauftragnehmer nur mit vorheriger Genehmigung; gleiche Pflichten weitergegeben | Q-14 (Art. 28 Abs. 2 und 4) | Liste der Unterauftragnehmer | M6 quartalsweise |
| P-5 | Messbare Reaktions- und Lieferzeiten (SLA) mit den Werten aus dem Anhang (Abschnitt 8) | 05d; Annahmen A-29 bis A-31, A-35 | SLA-Anlage | M5 Schritt 11 (Testlauf), M6 |
| P-6 | Regelmäßiger Bericht (Monat oder Quartal) mit den vereinbarten Kennzahlen | Grundlage der Scorecard | Bericht | M6 Schritt 1 |
| P-7 | Auditrecht: Einsicht und Vor-Ort-Prüfung mit angemessener Ankündigung | Q-14 (Art. 28 Abs. 3 h) | Vertragsklausel | M6 Jahresaudit |
| P-8 | Proaktive Meldung von Abweichungen und Sicherheitsvorfällen: **Datenpannen unverzüglich, spätestens binnen 24 Stunden**, damit unsere 72-Stunden-Frist haltbar bleibt | Q-06; 24 Stunden ist Vorschlag (A-37) | Notfallkontakt, Meldeprozess | M6; U7 |
| P-9 | Rechte an Quellcode, Dokumentation und Daten bei uns oder Herausgabe auf Verlangen | Eigenbesitz der Kernlogik (Beschluss I.5); Exit | Vertragsklausel, Hinterlegung | M5 Schritt 6; M7 |
| P-10 | Exit-Klausel: Kündigungsfrist, Datenübergabe in vereinbartem Format, Übergangsunterstützung, **Löschbestätigung** | Q-14 (Löschung oder Rückgabe); M7 | Exit-Plan als Anlage | M7 Schritt 2, 8 |
| P-11 | Haftung und Versicherung: Mindestdeckung durch den Partner (Betrag offen) | Haftungsfragen (Z-11, Z-12) | Versicherungsnachweis | M5 Schritt 6 |
| P-12 | Geheimhaltung (NDA) und Wettbewerbsregeln | `05a` Abschnitt 2 | Vertrag | M5 Schritt 7 |
| P-13 | Zulassungen und Lizenzen nachweisen (Eichrecht, CE, Zahlungslizenz, Registrierung) | `05a` Abschnitt 3a, Z-1 bis Z-4 | Zertifikate, Bescheinigungen | M5 Schritt 6; M6 |
| P-14 | Dokumentierte Schnittstelle mit Versionierung; Änderungen mindestens 30 Tage vorher angekündigt (Vorschlag) | Schnittstellen zu Zahlung, Fulfillment, Hersteller; Stabilität | Schnittstellenbeschreibung | M5 Schritt 10; M6 |
| P-15 | Ersatzpartner für kritische Funktionen (Zahlung, Fertigung, Hosting) ab Skalierung; vorher Exit-Plan | Abhängigkeit vermeiden | Partnerliste mit Ersatz | M7; M4 |

### 5.4 Einbau je Partnergruppe
Die Tabelle zeigt, **wo** der Partner in unseren Prozessen steht, **wie** er angebunden wird und **woran** wir seine Qualität messen. Zeitwerte nennt der Anhang (Abschnitt 8).

| Partner | Rolle in unseren Prozessen | Anbindung (Schnittstelle) | Qualitätsmessung | Eskalation und Ersatz |
|---|---|---|---|---|
| Agentur und Hosting | App-Entwicklung, Release, Betrieb, Updates (K13, K12, U8) | Ticketsystem und Repository (Quellcode bei uns), Staging, Monitoring-Zugang | Termintreue je Sprint, Fehler nach Release, Hotfix-Zeit, Verfügbarkeit | R1; Exit-Plan mit Quellcode-Herausgabe; Zweitagentur prüfen |
| Entwicklungsdienstleister Gadget | Design, Firmware, Messlogik, Labortest (K14) | Lastenheft T-1 bis T-9, Review-Termine, Dokumentation | Einhaltung Meilensteine, Testprotokolle, Zulassungsfähigkeit | R2; Rechte an Design und Firmware bei uns |
| Fertiger | Prototyp, Erstserie, Nachbestellung, Garantiefall (K14, K15, K11) | Bestell- und Prüfprozess, Wareneingangsprüfung, Chargennummern | Lieferzeit, Fehlerquote je Lieferung, Garantie-Reaktion | R2; Mindestabnahme verhandeln; zweiter Fertiger ab Skalierung |
| Prüfstellen und Eichbehörde | Eichrechtliche Bewertung, CE (K14, U4) | Prüfplan, Musterübergabe, schriftliche Bescheinigung | Bescheinigung vor Serie (100 %) | R2; Gate N-2; keine Versandfreigabe ohne Zulassung |
| App-Stores | Veröffentlichung (K13) | Store-Konten, Release-Prozess | Ablehnungsquote, Prüfzeit | R1; Hotfix-Weg |
| Zahlungsdienstleister | KYC, Einzug, Settlement, Auszahlung, Pfand, Erstattung (K2, K3, K5, K6, K9, K10) | API (Connect-Modell), Webhooks, Auszahlungsplan, Berichte für Buchhaltung | Auszahlung am Termin, Ausfallquote, Abgleich Buchhaltung ohne Differenz, Erstattungszeit | R5/R6; Ausfall → Zweitanbieter ab Skalierung; Lizenzfrage (Z-3) im Vertrag |
| Fulfillment | Lager, Kommissionierung, Wareneingang, Rückgabeprüfung (K2, K10, K11, K15) | Bestell-API oder Datei, Statusmeldungen, Prüfprotokoll | Zeit bis Versand, Fehlversand, Prüfdauer bei Rückgabe, Bestandsgenauigkeit | R2; Bestandsabgleich monatlich; Ersatzlager |
| Paketdienst | Hin- und Rücktransport (K2, K10, K11) | Labelerzeugung, Sendungsverfolgung | Laufzeit, Verlustquote | R2; Mehrere Dienste möglich |
| Versicherer | Police, Schadenprüfung und Regulierung (K8) | Schadenmeldeformular, Portal, Ansprechperson | Zeit Meldung bis Entscheidung (Obergrenze ein Monat, Q-09), Ablehnungsquote | R6; Rahmenvertrag; Wechsel nur zum Policenende |
| Wallbox-Hersteller | Schnittstelle, Freischaltung, Dokumentation (K2, K12) | OCPP/Modbus/MQTT/HTTP, Anfrageweg | Antwortzeit, Stabilität der Schnittstelle | R1; Kompatibilitätsliste, Fallback offene Schnittstellen |
| Elektriker und Installateure | Einbau bei Option B, Empfehlung, Installationsservice (K2, K1) | Terminportal oder E-Mail, Checkliste, Foto-Dokumentation | Termintreue, Fehlerquote bei Einbau, Kundenzufriedenheit | R2/R3; Rahmenvertrag, Qualifikationsnachweis |
| Vertriebspartner (PV-Installateure, Stadtwerke, Hausverwaltungen) | Kontaktübergabe und Empfehlung (K1, K16) | Übergabeformular mit Einwilligung, Material | Konversion je Partner, Kosten je aktivem Anbieter (A-24) | R3; Vergütung im Vertrag; Datenschutz bei Kontaktdaten |
| Kanzlei | Rechtsprüfung, Verträge, Marke, Eichrecht (M4, M5, U1 bis U4, U10, K14) | Auftragsportal oder E-Mail, Fristenliste | Antwortzeit, Verwertbarkeit der Auskunft, Kosten je Auftrag | R6; Zweitmeinung bei Risiko |
| Steuerberatung | Buchhaltung, Voranmeldung, Jahresabschluss (U5) | Beleg- und Datenübergabe monatlich, Datev-Export o. Ä. (offen) | Fristeinhaltung (10. Tag, Q-13), Fehler je Voranmeldung | R5; Vertretung R6 |
| Auftragsverarbeiter (Datenschutz) | Auskunft, Löschung, Datenpanne (U7) | AVV, Meldekette, Notfallkontakt 24/7 (Vorschlag) | Zuarbeit innerhalb 3 bis 7 Arbeitstage (Annahme), Meldung binnen 24 Stunden | R6; Audit |
| Notar, Bank und Ämter | Gründung, Registrierung, Gewerbe (U1, U4) | Termin, Formulare | Fristen und Vollständigkeit | R6; einmalige Leistungen |
| Förderstellen, Hochschule, Investoren | Finanzierung (U6) | Antrag, Gespräch | Bearbeitungsdauer, Auflagen erfüllt | R5; Reihenfolge nach Beschluss E-6 |

### 5.5 Partner-Prozess-Matrix (aus dem Prozessmodell)
● = Partner wirkt in diesem Prozess mit (externer Schritt oder Frist). M5 und M6 gelten für alle Partner.

| Partner | M4 | M5 | K1 | K2 | K5 | K6 | K8 | K9 | K10 | K11 | K12 | K13 | K14 | K15 | K16 | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | U10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Agentur und Hosting |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  | ● |  |  |  |  |  |  |  | ● |  |
| Entwicklungsdienstleister Gadget |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |
| Fertiger |  |  |  |  |  |  |  |  |  | ● |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |
| Prüfstellen und Eichbehörde |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |
| App-Stores |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |
| Zahlungsdienstleister |  |  |  | ● | ● | ● | ● | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Fulfillment |  |  |  | ● |  |  |  |  | ● | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| Paketdienst |  |  |  | ● |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Versicherer |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Wallbox-Hersteller |  |  |  | ● |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Elektriker und Installateure |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Vertriebspartner (PV-Installateure, Stadtwerke, Hausverwaltungen) |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Kanzlei | ● | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  | ● | ● | ● | ● |  |  |  |  | ● |
| Steuerberatung |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |
| Auftragsverarbeiter (Datenschutz) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |
| Notar, Bank und Ämter |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  | ● |  |  |  |  |  |
| Förderstellen, Hochschule, Investoren |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |

### 5.6 Einbindungs-Checkliste (Gate vor dem Produktivbetrieb)
Ein Partner geht erst in den Produktivbetrieb (M5 Schritt 12), wenn **alle** Punkte erfüllt sind:

| Nr. | Prüfpunkt | Nachweis | Verantwortlich |
|---|---|---|---|
| 1 | Vertrag mit SLA, Eskalationsweg und Exit-Klausel unterzeichnet (P-1, P-10) | Vertrag | R6 |
| 2 | AVV und Datenstandort EU geprüft, Unterauftragnehmer bekannt (P-2 bis P-4) | AVV, Liste | R6 |
| 3 | Zugänge und Rollen eingerichtet (Prinzip der geringsten Rechte), Notfallkontakt hinterlegt | Zugangsliste | R1/R2 |
| 4 | Schnittstelle beschrieben und getestet (P-14) | Testprotokoll | R1/R2 |
| 5 | Testlauf im Echtbetrieb: SLA-Werte gemessen und erreicht (M5 Schritt 11) | Messwerte | Fachrolle |
| 6 | Zulassungen und Lizenzen vorgelegt (P-13) | Zertifikate | R6 |
| 7 | Exit-Plan und Ersatzpartner (bzw. Begründung) dokumentiert (P-10, P-15) | Anlage | R6 |
| 8 | Eintrag in die Partnerliste, Scorecard angelegt, nächstes Review terminiert (M6) | Partnerliste | R6 |

### 5.7 Partner-Scorecard (Vorschlag)
Die Scorecard bewertet jeden Partner quartalsweise (M6). Dimensionen, Gewichte und Ampelgrenzen sind **Vorschläge (Annahme A-37)**; die Gruppe legt sie fest.

| Dimension | Beispielkennzahlen | Gewicht (Vorschlag) |
|---|---|---|
| Qualität | Fehlerquote, Nacharbeit, Ablehnungen, Zufriedenheit der Nutzer | 35 % |
| Termin | SLA-Einhaltung, Lieferzeit, Reaktionszeit | 25 % |
| Compliance | Zulassungen, Datenschutz, Meldungen, Audit | 20 % |
| Kommunikation | Erreichbarkeit, Berichte, Proaktivität | 10 % |
| Kosten | Preisstabilität, Abrechnungsfehler | 10 % |

Ampel: grün = Ziel erreicht, gelb = Abweichung mit Maßnahmenplan, rot = SLA verletzt oder Sicherheitsrisiko (→ Stufe 3). Schwellen als Prozentwerte erst nach den ersten zwei Quartalen Daten festlegen.

## 6 Qualität im Lebenszyklus der Prozesse
| Thema | Regel |
|---|---|
| **Dokumentenlenkung** | Prozesse, Zahlen und Annahmen liegen in Git; jede Änderung geht über Pull Request mit Review durch eine andere Person (Gruppenregel, U9); Änderungen an `CLAUDE.md`, `.claude/` und `GIT-ZUSAMMENARBEIT.md` brauchen zusätzlich Freigabe von Ben oder Jannik. Das Prozessmodell (`finanzen/durchlaufzeit_daten.py`) ist die Quelle von 05c bis 05e. |
| **Änderungsmanagement** | Eine Prozessänderung wird in M3 beschlossen (Maßnahme), in der Datendatei geändert, 05c bis 05e neu erzeugt, im Pull Request geprüft und den Betroffenen (Partner mit Schnittstelle) mitgeteilt. |
| **Kompetenz und Vertretung** | Jede Rolle hat eine Vertretung (05b); Prozessbeschreibungen sind so geschrieben, dass die Vertretung übernehmen kann; Onboarding neuer Mitglieder (U9). |
| **Freigaben (Gates)** | Gadget-Versand nur nach Eichrecht und CE; Partner-Produktivbetrieb nur nach Checkliste; App-Release nur nach Vier-Augen-Abnahme (K13 Schritt 6). |
| **Fehlerkultur** | Fehler und Beinahe-Fehler werden ohne Schuldzuweisung erfasst (Ticket, Lessons Learned); Ziel ist die Ursache, nicht die Person. |
| **Notfallübung** | Jährlich: Partnerausfall (M7 Notfall) und Datenpanne (U7) als Übung, mit Messung der Reaktionszeit gegen 05d. |

## 7 Qualitätssicherung nach Phasen
| Phase | Schwerpunkt | Maßnahmen |
|---|---|---|
| **Aufbaujahr** | Voraussetzungen und Gates | Prozesse dokumentieren (05c), Partner nach M5 auswählen (SLA, AVV, Exit), Eichrecht und Recht klären, Messpunkte in der Plattform anlegen |
| **Pilot 2027** | Messen und lernen | Kennzahlen je Prozess erheben, Annahmen A-27 bis A-37 durch Messwerte ersetzen, monatliches M3, quartalsweises M6, erste Notfallübung |
| **Skalierung 2028 bis 2031** | Dauerhaft absichern | Jahresaudit je kritischem Partner, Zweitpartner für Zahlung, Fertigung und Hosting, eigene Qualitätsrolle, ISO-9001-Zertifizierung prüfen, Support extern oder eigene Stellen |

## 8 Anhang: SLA-Entwurf je Partner (aus den Prozessen)
Zeiten der Partner- und Behördenschritte (extern in Arbeitstagen AT, Fristen und Wartezeiten in Kalendertagen KT) aus 05c. „Ziel normal“ ist der Zielwert, „Obergrenze“ die Eskalationsschwelle. **Quelle:** Q belegt, S sekundär, A Annahme (A-29 bis A-31, A-35); die Werte sind Verhandlungsgrundlage, nicht zugesagt.

| Partner | Prozess | Leistung (Schritt) | Art | Ziel normal | Obergrenze max | Quelle |
|---|---|---|---|---|---|---|
| Agentur und Hosting | K12 | 5 Profil entwickeln (Firmware und Backend) | extern | 10,0 AT | 25,0 AT | A-35 |
| Agentur und Hosting | K13 | 4 Entwicklung | extern | 20,0 AT | 40,0 AT | A-35 |
| Agentur und Hosting | K16 | 3 Gestaltung und Druck extern | extern | 7,0 AT | 14,0 AT | A-29 |
| Agentur und Hosting | U8 | 3 Test auf Staging | extern | 2,0 AT | 5,0 AT | A-29 |
| Agentur und Hosting | U8 | 4 Einspielen | extern | 0,5 AT | 1,0 AT | A-29 |
| Agentur und Hosting | U8 | 8 Behebung | extern | 1,0 AT | 3,0 AT | A-29 |
| Entwicklungsdienstleister Gadget | K14 | 6 Design und Entwicklung (Hardware, Firmware, Messlogik) | extern | 80,0 AT | 160,0 AT | A-35 |
| Entwicklungsdienstleister Gadget | K14 | 8 Labortest und Fehlerbehebung | extern | 10,0 AT | 20,0 AT | A-35 |
| Fertiger | K11 | 8 Fehlerursache, Garantiefall mit dem Fertiger (Gewährleistung, Q-11: zwei Jahre ab Ablieferung) | extern | 15,0 AT | 30,0 AT | A-29 |
| Fertiger | K14 | 7 Prototypen fertigen (Teile, Bestückung, Gehäuse) | extern | 15,0 AT | 25,0 AT | S-03+A-35 |
| Fertiger | K14 | 13 Erstserie fertigen (inklusive Mindestabnahme) | extern | 40,0 AT | 70,0 AT | A-35 |
| Fertiger | K14 | 15 Versand an das Fulfillment und Einlagerung | extern | 4,0 AT | 8,0 AT | A-30 |
| Fertiger | K15 | 3 Auftragsbestätigung | extern | 2,0 AT | 5,0 AT | A-29 |
| Fertiger | K15 | 4 Fertigung | extern | 30,0 AT | 50,0 AT | A-35 |
| Fertiger | K15 | 5 Versand an das Fulfillment | extern | 3,0 AT | 5,0 AT | A-30 |
| Prüfstellen und Eichbehörde | K14 | 2 Schriftliche Auskunft der Eichbehörde (Gate N-2) | extern | 30,0 AT | 60,0 AT | A-31 |
| Prüfstellen und Eichbehörde | K14 | 10 Eichrechtliche Konformitätsbewertung (Prüfstelle) | extern | 60,0 AT | 120,0 AT | A-31 |
| Prüfstellen und Eichbehörde | K14 | 11 CE-Prüfung (EMV, Sicherheit, ggf. Funk) | extern | 25,0 AT | 50,0 AT | A-31 |
| App-Stores | K13 | 8a Prüfung Apple (mindestens 50 % unter 24 h, 90 % unter 48 h) | Frist/Wartezeit | 1,0 KT | 2,0 KT | Q-03 |
| App-Stores | K13 | 8b Prüfung Google (meist bis zu 7 Tage) | Frist/Wartezeit | 2,0 KT | 7,0 KT | Q-04 |
| App-Stores | K13 | 8c Geschlossener Test, 14 aufeinanderfolgende Tage (laut Seite für persönliche Konten) | Frist/Wartezeit | 14,0 KT | 14,0 KT | Q-04 |
| Zahlungsdienstleister | K2 | 3 Identitäts- und Kontoprüfung beim Zahlungsdienstleister (KYC) | extern | 1,0 AT | 3,0 AT | A-29 |
| Zahlungsdienstleister | K5 | 8 Erstattung beim Zahlungsdienstleister | extern | 3,0 AT | 5,0 AT | A-29 |
| Zahlungsdienstleister | K6 | 3b Lastschrift einziehen (Vorankündigung bis zu 14 Tage, kürzer vereinbar) | Frist/Wartezeit | 1,0 KT | 14,0 KT | Q-08 |
| Zahlungsdienstleister | K6 | 4 Abwicklung beim Zahlungsdienstleister (Settlement) | extern | 3,0 AT | 3,0 AT | Q-01 |
| Zahlungsdienstleister | K6 | 4b Erste Auszahlung frühestens (7 bis 14 Kalendertage nach der ersten Zahlung) | Frist/Wartezeit | 10,5 KT | 14,0 KT | Q-01 |
| Zahlungsdienstleister | K6 | 8 Überweisung auf das Bankkonto des Anbieters | extern | 2,0 AT | 4,0 AT | Q-01 |
| Zahlungsdienstleister | K8 | 5b Auszahlung über den Zahlungsdienstleister | extern | 3,0 AT | 5,0 AT | A-29 |
| Zahlungsdienstleister | K9 | 5 Ausgleich, Erstattung oder Provisionsanpassung | extern | 3,0 AT | 5,0 AT | A-29 |
| Zahlungsdienstleister | K9 | 5b Erneuter Einzug, Mahnung oder Abschreibung | extern | 6,0 AT | 10,0 AT | A-29 |
| Zahlungsdienstleister | K9 | 4c Entscheidung des Kartenanbieters | extern | 20,0 AT | 40,0 AT | A-29 |
| Zahlungsdienstleister | K10 | 9 Gutschrift beim Zahlungsdienstleister | extern | 5,0 AT | 10,0 AT | A-29 |
| Fulfillment | K2 | 6 Kommissionierung und Verpackung | extern | 1,0 AT | 2,0 AT | A-29 |
| Fulfillment | K10 | 5 Wareneingang und Sichtprüfung | extern | 2,0 AT | 5,0 AT | A-29 |
| Fulfillment | K10 | 6 Funktions- und Siegelprüfung | extern | 1,0 AT | 3,0 AT | A-29 |
| Fulfillment | K10 | 10 Aufbereitung und Wiedereinlagerung oder Ausmusterung | extern | 3,0 AT | 7,0 AT | A-29 |
| Fulfillment | K11 | 4 Ersatzgerät kommissionieren (Vorab) | extern | 1,0 AT | 2,0 AT | A-29 |
| Fulfillment | K11 | 5s Transport und Prüfung beim Fulfillment | extern | 5,0 AT | 8,0 AT | A-30 |
| Fulfillment | K11 | 5t Ersatzgerät versenden | extern | 3,0 AT | 5,0 AT | A-30 |
| Fulfillment | K15 | 6 Wareneingang und Stichprobenprüfung | extern | 2,0 AT | 3,0 AT | A-29 |
| Paketdienst | K2 | 7 Versand und Zustellung | extern | 2,0 AT | 3,0 AT | A-30 |
| Paketdienst | K10 | 4 Transport zum Fulfillment | extern | 3,0 AT | 5,0 AT | A-30 |
| Paketdienst | K11 | 4b Versand des Ersatzgeräts | extern | 2,0 AT | 3,0 AT | A-30 |
| Versicherer | K8 | 7 Prüfung durch den Versicherer (Obergrenze: ein Monat, danach Abschlagsanspruch) | extern | 12,0 AT | 22,0 AT | Q-09+A-29 |
| Versicherer | K8 | 8 Regulierung und Zahlung | extern | 7,0 AT | 14,0 AT | A-29 |
| Wallbox-Hersteller | K2 | 8b Schnittstelle beim Wallbox-Hersteller freischalten lassen (parallel zu 5 bis 7) | extern | 5,0 AT | 10,0 AT | A-29 |
| Wallbox-Hersteller | K12 | 3 Anfrage beim Hersteller (Freischaltung, Dokumentation) | extern | 7,0 AT | 20,0 AT | A-29 |
| Elektriker und Installateure | K2 | 8c Elektriker-Termin und Einbau | extern | 8,0 AT | 15,0 AT | A-29 |
| Vertriebspartner (PV-Installateure, Stadtwerke, Hausverwaltungen) | K1 | 0 Partner übergibt Kontakt (mit Einwilligung des Interessenten) | extern | 3,0 AT | 7,0 AT | A-29 |
| Kanzlei | M4 | 7 Externe Rechtsprüfung | extern | 7,0 AT | 15,0 AT | A-29 |
| Kanzlei | M5 | 7b Vertragsprüfung durch Kanzlei | extern | 7,0 AT | 15,0 AT | A-29 |
| Kanzlei | K14 | 3 Rechtsprüfung Eichrecht und Haftung | extern | 10,0 AT | 20,0 AT | A-29 |
| Kanzlei | U1 | 3 Prüfung durch die Kanzlei | extern | 5,0 AT | 10,0 AT | A-29 |
| Kanzlei | U2 | 2 Anwaltliche Ersteinschätzung zur Verwechslungsgefahr | extern | 7,0 AT | 14,0 AT | A-29 |
| Kanzlei | U3 | 3 Kanzleiprüfung | extern | 10,0 AT | 20,0 AT | A-29 |
| Kanzlei | U4 | 2 Rechtsauskunft oder Beratung | extern | 10,0 AT | 20,0 AT | A-31 |
| Kanzlei | U10 | 3 Preis- und kartellrechtliche Prüfung | extern | 7,0 AT | 15,0 AT | A-29 |
| Steuerberatung | U5 | 3 Buchung und Vorbereitung der Voranmeldung | extern | 5,0 AT | 8,0 AT | A-29 |
| Steuerberatung | U5 | 3j Bilanz und GuV erstellen | extern | 25,0 AT | 45,0 AT | A-29 |
| Auftragsverarbeiter (Datenschutz) | U7 | 2b Auftragsverarbeiter liefern zu (Unterstützungspflicht) | extern | 3,0 AT | 7,0 AT | Q-14+A-29 |
| Notar, Bank und Ämter | U1 | 4 Notartermin vereinbaren (Engpass, Wartezeit) | Frist/Wartezeit | 10,0 KT | 21,0 KT | S-01+A-31 |
| Notar, Bank und Ämter | U1 | 5 Bankkonto eröffnen und Stammkapital einzahlen (parallel) | extern | 7,0 AT | 15,0 AT | S-01+A-31 |
| Notar, Bank und Ämter | U1 | 7 Handelsregisteranmeldung durch den Notar | extern | 2,0 AT | 5,0 AT | A-31 |
| Notar, Bank und Ämter | U1 | 8 Eintragung durch das Registergericht (Gesellschaft entsteht erst jetzt) | extern | 5,0 AT | 15,0 AT | S-01 |
| Notar, Bank und Ämter | U1 | 9 Gewerbeanmeldung | extern | 3,0 AT | 7,0 AT | A-31 |
| Notar, Bank und Ämter | U1 | 10b Steuernummer durch das Finanzamt | extern | 10,0 AT | 25,0 AT | A-31 |
| Notar, Bank und Ämter | U2 | 6 Prüfung und Eintragung durch das DPMA (3 bis 4 Monate, bis 8 Monate; Schutz ab Anmeldetag) | extern | 80,0 AT | 170,0 AT | S-02 |
| Notar, Bank und Ämter | U4 | 5 Bestätigung der Stelle | extern | 10,0 AT | 30,0 AT | A-31 |
| Notar, Bank und Ämter | U4 | 8 Bestätigung der Behörde | extern | 15,0 AT | 40,0 AT | A-31 |
| Förderstellen, Hochschule, Investoren | U6 | 4 Abstimmung mit Hochschule oder Partner | extern | 10,0 AT | 20,0 AT | A-31 |
| Förderstellen, Hochschule, Investoren | U6 | 6 Prüfung durch Förderstelle oder Investor (inklusive Rückfragen) | extern | 60,0 AT | 120,0 AT | A-31 |
| Förderstellen, Hochschule, Investoren | U6 | 7 Entscheid und Verhandlung der Konditionen | extern | 20,0 AT | 40,0 AT | A-31 |
| Förderstellen, Hochschule, Investoren | U6 | 9 Auszahlung der Mittel | extern | 20,0 AT | 40,0 AT | A-31 |

## 9 Offene Punkte und nächste Schritte
1. Gruppe bestätigt Qualitätsziele (Abschnitt 2), Partner-Standards P-1 bis P-15 (5.3), Checkliste (5.6) und Scorecard (5.7).
2. Konkrete Partner auswählen und Angebote einholen (M5); SLA-Werte aus dem Anhang als Verhandlungsbasis nutzen.
3. Rechtsprüfung der Vertragsstandards (AVV, Haftung, Exit, Quellcode) durch Kanzlei (U3).
4. Messpunkte in der Plattform festlegen (R1): Welche Kennzahl kommt aus welchem Ereignis (Reservierung, Start, Ende, Ticket)?
5. Zielwerte für Quoten festlegen, wenn Pilotdaten vorliegen (Q1, Q2, Q5, Q8, Q9).
6. ISO-9001-Anlehnung: Norm im Volltext prüfen, bevor eine Konformität behauptet wird; Zertifizierung nach dem Pilot bewerten.
