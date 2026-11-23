# Annahmen und Glossar

## Glossar
| Begriff | Definition |
|---|---|
| Wallbox | Private Ladestation für Elektroautos |
| Wallbox-Sharing | Privatpersonen stellen ihre Wallbox zeitweise anderen E-Auto-Fahrern zur Verfügung |
| DACH | Deutschland, Österreich, Schweiz |

## Annahmen
| ID | Annahme | Wert | Begründung/Quelle | Status |
|---|---|---|---|---|
| A-01 | _offen_ | | | offen |
| A-02 | Gadget-Herstellkosten pro Anbieter | _offen_ | Kosten stehen noch nicht fest; Recherche nötig | offen |
| A-03 | Gadget-Pfand | _offen_ | Pfand mit Rückerstattung bei Rückgabe (bestätigt 2026-10-26); Höhe wird im Pilot mit zwei Varianten getestet; für den Finanzplan eine Planannahme mit Spanne nötig, orientiert an den Herstellkosten (A-02) | offen |
| A-04 | Gesamtbestand privater Wallboxen in Deutschland | 2.359 Tsd. (2023); Prognose 4.069 Tsd. (2030) | AlixPartners über Statista (P-05, `recherche/statista-auswertung.md` S-1), Methodik unbekannt; Untergrenze ca. 690.000 geförderte (P-01) | Quelle belegt, Definition offen |
| A-05 | Zeitbudget je Teammitglied für das Projekt | 5 bis 10 Stunden pro Woche | Angabe der Gruppe im Ressourcen-Grill-me vom 2026-10-26 (Schätzung, nicht belegt); gilt neben dem dualen Studium | Annahme der Gruppe |
| A-06 | Mindestzahl aktiver Anbieter je Pilotregion zum Pilotstart | Vorschlag 2026-11-09: 10 / 30 / 60 (`finanzen/marktgroesse-szenarien.md`) | Wert nach Kapazität und Umfrage festlegen (Beschluss 2026-10-26: Zielwert als Annahme) | offen |
| A-07 | Eigenmittel der Gründer (Betrag je Person) | _offen_ | Freiwillig und unterschiedlich (Beschluss 2026-10-26); Betrag vor Gründung abstimmen | offen |
| A-08 | Teilungsbereitschaft der Wallbox-Besitzer (Spanne) | Vorschlag 2026-11-09: 1 % / 3 % / 5 % (`finanzen/marktgroesse-szenarien.md`) | Nicht belegbar (`recherche/teilungs-und-zahlungsbereitschaft.md`); Spanne pessimistisch/realistisch/optimistisch festlegen | offen |
| A-09 | Zahlungsbereitschaft der Fahrer für geteiltes Laden | _offen_ | Orientierung: 6,84 € je 100 km für Laden insgesamt (Fraunhofer ISI, Befragte aus Mehrparteienhäusern, hypothetisch); keine Studie zu Wallbox-Sharing | offen |
| A-10 | Milieu der Fahrer | Alle E-Auto-Fahrer ohne direkten Zugriff auf eine Wallbox an ihrer Wohnung; Kern F1 Mieter | Definition von Ben (2026-11-09), nicht erhoben und nicht belegt; Prüfung durch Umfrage/Interviews. Beschluss: `kapitel/00d-geschaeftsmodell-zielmarkt-beschluesse.md` | Annahme der Gruppe |
| A-11 | Milieu der Anbieter | Alle Wallbox-Besitzer (privat, gewerblich); Akquise-Schwerpunkt auf Wallboxen mit PV-Anlage | Definition von Ben (2026-11-09), nicht erhoben und nicht belegt. Angebot bleibt für jede Wallbox offen | Annahme der Gruppe |
| A-12 | Freie Stunden je Wallbox und Tag (teilbare Zeit) | Vorschlag: 3 / 6 / 10 h | Szenarien pessimistisch/realistisch/optimistisch; Claude schlägt vor, Gruppe prüft (Beschluss 2026-11-09). Orientierung: pv magazine, Juni 2026 („über 90 % ungenutzt“, eine Quelle) | offen |
| A-13 | Anteil der Wallboxen mit PV-Kopplung | _offen_ | Keine belegte Zahl; für den PV-Schwerpunkt der Akquise nötig (Beschluss 2026-11-09). Recherche oder Spanne festlegen | offen |
| A-14 | kWh-Preisspanne PV-Strom und Normal-Strom, Provisionssatz (in den Preis eingerechnet) | _offen_ | Zwei Preisspannen (Beschluss 2026-11-09); Orientierung: Cocharge 0,59 €/kWh brutto (Herstellerseite, 2026-10-26); Provisionssatz nur als Annahme | offen |
| A-15 | kWh je Anbieter-Wallbox und Monat | pessimistisch 100 / realistisch 200 / optimistisch 340 | Annahme (2026-11-09); 340 = Cocharge-Rechner (Herstellerangabe, `recherche/branchenrendite.md` R-04), nicht gemessen. Verwendung: `finanzen/unit-economics.md` | Annahme der Gruppe, zu prüfen |
| A-16 | kWh je Ladevorgang | 20 | Frei gesetzt, nicht belegt (Unit Economics) | Annahme, zu prüfen |
| A-17 | Zahlart-Mix | 100 % Karte EWR (vorsichtig) | Frei gesetzt; Stripe-Listenpreise als Beispiel, kein Anbieterbeschluss | Annahme, zu prüfen |
| A-18 | Anteil der Fahrer ohne Heimladen, die Sharing nutzen | Vorschlag: 1 % / 3 % / 5 % | Frei gesetzt, nicht belegt; größter Hebel der Marktgröße (`finanzen/marktgroesse-szenarien.md`) | Annahme, zu prüfen |
| A-19 | kWh je Monat und Fahrer über Sharing | Vorschlag: 100 / 150 / 200 | Frei gesetzt, nicht belegt | Annahme, zu prüfen |
| A-20 | Ladeleistung je Wallbox | 11 kW | Typischer Wert, frei gesetzt, nicht belegt | Annahme, zu prüfen |
| A-21 | Kalkulatorischer Stundensatz für unbezahlte Teamzeit | _offen_ | Vergleichssatz mit Quelle nötig (`kapitel/07a-kostenstruktur.md`, Abschnitt 3.1) | offen |
| A-22 | Dauer des Gründungs- und Aufbaujahres bis Pilotstart | Modellwert (Programm-Netzplan, `kapitel/05d-durchlaufzeiten.md`): normal 463 Kalendertage, minimal 220, maximal 997; Aufbaubeginn 2026-12-01 angenommen | Ergebnis aus Annahmen A-27 bis A-36, nicht belegt; hängt an Gadget-Entwicklung und Zulassung (Gate N-2) | Modellwert, Gruppe prüft |
| A-23 | Reserve (Aufschlag auf die Kostensumme) | _offen_ | Spanne mit Begründung festlegen (Excel Nr. 31) | offen |
| A-24 | Akquisekosten je gewonnenem aktiven Anbieter | _offen_ | im Pilot messen (`kapitel/04a-marketing-mix-4p.md`, Abschnitt 5.4) | offen |
| A-25 | Akquisekosten je aktivem Fahrer | _offen_ | im Pilot messen | offen |
| A-26 | Supportstunden je aktivem Nutzer und Monat | _offen_ | im Pilot messen (`kapitel/07a-kostenstruktur.md`, Abschnitt 3.2) | offen |
| A-27 | Interner Arbeitsaufwand je Prozessschritt (Stunden, min / normal / max) | siehe `finanzen/durchlaufzeit_daten.py` (Schritte mit Quelle A-27) | Schätzung der Gruppe bzw. von Claude, nicht gemessen; im Pilot messen | Annahme, zu prüfen |
| A-28 | Teamverfügbarkeit je Person und Woche; Wartezeit bis zum Gruppentermin | 10 / 7,5 / 5 Stunden je Woche; Gruppentermin 0 / 3 / 7 Tage | abgeleitet aus A-05 (5 bis 10 Stunden je Woche); Gruppentermin frei gesetzt | Annahme, zu prüfen |
| A-29 | Reaktions- und Lieferzeiten der Partner (Agentur, Fertiger, Fulfillment, Versicherer, Kanzlei, Steuerberatung, Zahlungs-KYC) | je Schritt in Arbeitstagen, siehe Datendatei und `kapitel/05e-qualitaetssicherung-partner.md` Anhang | frei gesetzt, nicht belegt; Angebote ersetzen den Wert | Annahme, zu prüfen |
| A-30 | Paketlaufzeit Inland (Hinweg) und Retoure | Hinweg 1 / 2 / 3, Rückweg 2 / 3 / 5 Werktage | keine belegte Inlandszahl gefunden (`recherche/durchlaufzeiten-quellen.md` Abschnitt C) | Annahme, zu prüfen |
| A-31 | Zeiten von Behörden, Prüfstellen, Notar, Registern und Förderstellen ohne belegte Zahl (Eichamt-Auskunft 10 / 30 / 60 AT, Eichrechts-Konformitätsbewertung 30 / 60 / 120 AT, CE-Prüfung 15 / 25 / 50 AT u. a.) | siehe Datendatei | keine Dauer recherchierbar; Anfragen bei Eichamt und Prüfstellen nötig | Annahme, zu prüfen |
| A-32 | Kundenreaktionszeiten (Anbieter und Fahrer reagieren auf Aufforderungen, Einrichtung, Bedenkzeit) | je Schritt in Kalendertagen, z. B. Bedenkzeit Anbieter 2 / 7 / 21 | frei gesetzt, durch Pilot und Interviews zu prüfen | Annahme, zu prüfen |
| A-33 | Auszahlungsrhythmus an Anbieter | monatlich (Wartezeit bis zum Termin 0 / 15 / 31 Tage) | Cocharge zahlt monatlich (`recherche/wettbewerber.md`); Entscheidung offen | Annahme, offen |
| A-34 | Ladedauer je Vorgang | 0,9 / 1,8 / 3,6 Stunden | abgeleitet aus A-16 (20 kWh) und A-20 (11 kW); 0,9 h bei 10 kWh, 3,6 h bei halber Leistung | Annahme, zu prüfen |
| A-35 | Entwicklungs-, Fertigungs- und Testzeiten (App-MVP 30 / 60 / 120 AT, Gadget-Entwicklung 40 / 80 / 160 AT, Erstserie 25 / 40 / 70 AT, Feldtest 14 / 28 / 56 KT u. a.) | siehe Datendatei | Prototypzeiten teils sekundär (S-03); sonst frei gesetzt | Annahme, zu prüfen |
| A-36 | Dauer bis die Mindestzahl Anbieter (A-06) vorregistriert ist | 60 / 120 / 240 Kalendertage | frei gesetzt, nicht belegt | Annahme, zu prüfen |
| A-37 | SLA-Vorschläge für Partner (Datenpanne-Meldung binnen 24 Stunden, Schnittstellenänderung 30 Tage vorher, Scorecard-Gewichte 35 / 25 / 20 / 10 / 10 %) | siehe `kapitel/05e-qualitaetssicherung-partner.md` | Vorschläge, keine Marktwerte | Annahme, zu prüfen |
