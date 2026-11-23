# 5c Prozesse: Landkarte und vollständige Dokumentation (Entwurf)

Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-11 (`ABGABENPLAN.md`) · Verantwortlich: Ben

Diese Datei dokumentiert **alle Prozesse des Unternehmens** (Führung, Kern, Unterstützung) in Aufbaujahr, Pilot und Skalierung. Die Durchlaufzeiten je Prozess und Variante, die Methode und die Datenbasis stehen in `kapitel/05d-durchlaufzeiten.md`; die dauerhafte Qualitätssicherung und die Einbindung der Partner in diese Prozesse in `kapitel/05e-qualitaetssicherung-partner.md`. **Diese Datei und die Tabellen in 05d werden aus `finanzen/durchlaufzeit_daten.py` erzeugt** (`python3 finanzen/durchlaufzeit_rechner.py`); Änderungen an Schritten oder Zeiten gehören in die Datendatei, nicht von Hand in die Markdown-Dateien.

**Grundlagen:** `kapitel/00d-geschaeftsmodell-zielmarkt-beschluesse.md`, `kapitel/02-produkt-dienstleistung.md`, `Produktpolitik/Produktpolitik.md`, `kapitel/04a-marketing-mix-4p.md`, `kapitel/05a-ressourcen.md`, `kapitel/05b-rollen-kompetenzbereiche.md`, `kapitel/07a-kostenstruktur.md`, `GIT-ZUSAMMENARBEIT.md`, `ONBOARDING.md`, `recherche/zahlungsdienstleister.md`. **Regel für Zahlen:** Zeiten stehen mit Quelle (Q, S, B) oder als Annahme mit ID (A-27 bis A-36).

## 1 Aufbau und Lesehilfe
- **Prozessklassen** wie im Prozessmanagement üblich: **Führungsprozesse (M)** steuern das Unternehmen, **Kernprozesse (K)** erzeugen den Kundennutzen, **Unterstützungsprozesse (U)** stellen Voraussetzungen bereit.
- **Je Prozess:** Steckbrief (Ziel, Auslöser, Ergebnis, Verantwortliche, Partner, Schnittstellen, Kennzahlen, Risiken, Änderung bei Skalierung), **Ablauftabelle** (alle Schritte mit Verantwortlichem, Schrittart, Vorgängern, Zeitspanne und Quelle) und **Ablaufdiagramm** (Mermaid, wird auf GitHub dargestellt).
- **Varianten** (mehrere Wege): Ein Prozess hat mehrere Varianten, wenn derselbe Auslöser über verschiedene Wege zum Ergebnis führt (z. B. Selbstinstallation oder Elektriker). Schritte, die nicht für alle Varianten gelten, tragen in der Tabelle die Spalte „Variante“.
- **Schrittarten:** **intern** = Arbeit des Teams in Personenstunden (wird mit der begrenzten Teamzeit A-05 gestreckt); **extern** = Dauer bei einem Partner, einer Behörde oder Prüfstelle in Arbeitstagen (AT); **Echtzeit** = automatisch oder in Echtzeit ablaufend, in Stunden; **Frist/Wartezeit** = Kalenderfrist oder Wartezeit in Kalendertagen (KT); **Verweis** = Dauer eines anderen Prozesses.
- **Zeitspanne** = Minimum / normal / Maximum in der Einheit der Schrittart. **Quelle:** **Q-nn** belegt, **S-nn** sekundär, **B-nn** Beschluss oder Repo-Regel, **A-nn** Annahme (`recherche/durchlaufzeiten-quellen.md`, `ANNAHMEN-GLOSSAR.md`).
- **Diagrammfarben:** grün = intern, blau = extern, grau = Echtzeit, gelb = Frist/Wartezeit, violett = Verweis; **rot umrandet** = kritischer Pfad der ersten Variante (realistisch, normal).
- **Rollen:** R1 Damian (Produkt, Software), R2 Jannik (Hardware, Zertifizierung, Logistik), R3 Niclas (Anbieter-Akquise, Pilot), R4 Gregor (Marketing, Marke), R5 Tim (Finanzen, Förderung), R6 Ben (Recht, Partner, Organisation) nach `05b`.

## 2 Prozesslandkarte
![Prozesslandkarte](../praesentation/grafiken/prozess-landkarte.png)

| ID | Prozess | Klasse | Phase | Verantwortlich | Varianten | Schritte |
|---|---|---|---|---|---|---|
| [M1](#m1) | Strategie- und Zielsteuerung | Führung | alle | R6 Ben | 1 | 7 |
| [M2](#m2) | Planung, Budget und Finanzcontrolling | Führung | alle | R5 Tim | 1 | 7 |
| [M3](#m3) | Qualitätsmanagement und kontinuierliche Verbesserung (PDCA) | Führung | alle | R6 Ben | 1 | 9 |
| [M4](#m4) | Risiko- und Compliance-Management | Führung | alle | R6 Ben | 2 | 8 |
| [M5](#m5) | Partnerauswahl und Onboarding in die Prozesse | Führung | Aufbau, Pilot, Skalierung | R6 Ben | 5 | 15 |
| [M6](#m6) | Partner-Monitoring, Audit und Eskalation | Führung | Pilot, Skalierung | R6 Ben | 3 | 14 |
| [M7](#m7) | Partnerwechsel und Exit | Führung | Pilot, Skalierung | R6 Ben | 2 | 9 |
| [K1](#k1) | Anbieter-Akquise (Kontakt bis Vorregistrierung) | Kern | Aufbau, Pilot, Skalierung | R3 Niclas | 3 | 8 |
| [K2](#k2) | Anbieter-Onboarding und Gadget-Lieferung | Kern | Pilot, Skalierung | R2 Jannik | 3 | 15 |
| [K3](#k3) | Fahrer-Onboarding | Kern | Pilot, Skalierung | R1 Damian | 2 | 6 |
| [K4](#k4) | Reservierung und Ladevorgang | Kern | Pilot, Skalierung | R1 Damian | 2 | 10 |
| [K5](#k5) | Nichtnutzung und Reservierungsgebühr | Kern | Pilot, Skalierung | R3 Niclas | 2 | 8 |
| [K6](#k6) | Abrechnung, Zahlung und Auszahlung | Kern | Pilot, Skalierung | R5 Tim | 3 | 11 |
| [K7](#k7) | Support und Störungsmanagement | Kern | Pilot, Skalierung | R3 Niclas | 3 | 11 |
| [K8](#k8) | Schaden und Versicherung | Kern | Pilot, Skalierung | R6 Ben | 2 | 11 |
| [K9](#k9) | Reklamation, Streitfall und Rückbuchung | Kern | Pilot, Skalierung | R3 Niclas | 3 | 11 |
| [K10](#k10) | Gadget-Rückgabe und Pfanderstattung | Kern | Pilot, Skalierung | R2 Jannik | 2 | 13 |
| [K11](#k11) | Gadget-Austausch bei Defekt (Garantie G-1) | Kern | Pilot, Skalierung | R2 Jannik | 3 | 13 |
| [K12](#k12) | Kompatibilitätsliste und Hersteller-Profile pflegen | Kern | Aufbau, Pilot, Skalierung | R1 Damian | 2 | 7 |
| [K13](#k13) | App-Entwicklung und Release | Kern | Aufbau, Pilot, Skalierung | R1 Damian | 3 | 12 |
| [K14](#k14) | Gadget-Entwicklung, Zulassung und Erstserie | Kern | Aufbau | R2 Jannik | 2 | 17 |
| [K15](#k15) | Gadget-Nachbestellung und Wareneingang | Kern | Pilot, Skalierung | R2 Jannik | 2 | 8 |
| [K16](#k16) | Marketing- und Kommunikationskampagne | Kern | Pilot, Skalierung | R4 Gregor | 2 | 10 |
| [U1](#u1) | Gründung und Rechtsform | Unterstützung | Aufbau | R6 Ben | 2 | 14 |
| [U2](#u2) | Marke und Kennzeichen (Prüfung bis Eintragung) | Unterstützung | Aufbau | R4 Gregor | 1 | 9 |
| [U3](#u3) | Verträge und AGB (Erstellung und Änderung) | Unterstützung | Aufbau, Pilot, Skalierung | R6 Ben | 2 | 8 |
| [U4](#u4) | Regulatorische Anmeldungen (Verpackung, Elektrogeräte, Ladepunkte) | Unterstützung | Aufbau | R6 Ben | 1 | 9 |
| [U5](#u5) | Buchhaltung und Steuern | Unterstützung | Pilot, Skalierung | R5 Tim | 2 | 7 |
| [U6](#u6) | Förderung und Finanzierung | Unterstützung | Aufbau, Pilot | R5 Tim | 2 | 9 |
| [U7](#u7) | Datenschutzanfragen und Datenpannen | Unterstützung | Pilot, Skalierung | R6 Ben | 2 | 11 |
| [U8](#u8) | IT-Betrieb und Sicherheit | Unterstützung | Pilot, Skalierung | R1 Damian | 2 | 10 |
| [U9](#u9) | Teamarbeit: Dokumentenänderung (Git) und Onboarding neuer Mitglieder | Unterstützung | alle | R6 Ben | 2 | 13 |
| [U10](#u10) | Preis- und Konditionsänderung | Unterstützung | Pilot, Skalierung | R5 Tim | 1 | 8 |

Zusammen **33 Prozesse**, **71 Varianten**, **338 Schritte**.

## 3 Prozessketten über die Prozesse hinweg
| Kette | Verlauf |
|---|---|
| Anbieter gewinnen und aktivieren | K1 → K12 (Kompatibilität) → K2 (inklusive Zahlungs-KYC und Gadget) → K6 (erste Auszahlung) |
| Ladevorgang | K3 (Fahrer-Onboarding) → K4 → K6; Nichtnutzung K5; Störung K7; Schaden K8; Streit K9 |
| Gadget-Lebenszyklus | K14 → K15 → K2 → (K11 bei Defekt) → K10 (Rückgabe) |
| Partner | M5 → (Betrieb mit M6) → M7; jeder Partnerschritt in K- und U-Prozessen setzt M5 voraus |
| Qualitätsregelkreis | alle Prozesse liefern Kennzahlen → M3 → Maßnahmen → M1/M2 → geänderte Prozesse (diese Datei) |
| Recht und Zulassung | U1 → U2 → U3, U4 → K14 (Gates N-2, N-3) → Pilotstart |

## 4 Prozessbeschreibungen

### M1

**M1 Strategie- und Zielsteuerung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · alle |
| Ziel | Ziele (Beschluss I.2) und Annahmen regelmäßig prüfen, Abweichungen erkennen, Entscheidungen der Gruppe herbeiführen und dokumentieren. |
| Auslöser | Quartalsende, Gate-Ergebnis, Pilotkennzahl außerhalb der Spanne, Wunsch eines Mitglieds. |
| Ergebnis | Beschluss in `kapitel/00d-…` bzw. Beschlussliste, angepasster Plan, aktualisierte Annahmen. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe (alle sechs) |
| Partner und Dritte | keine |
| Schnittstellen zu | M2, M3, M4, U9, U10 |
| Varianten (Wege) | 1) Standard |
| Kennzahlen (Qualität) | Beschlüsse mit Datum und Begründung dokumentiert: 100 %; Zeit von Abweichung bis Beschluss: Vorschlag ≤ 22 Tage (realistisch, normal, Variante „Standard“) |
| Risiken und Fehlerfälle | Entscheidungen ohne Datenbasis; Beschlüsse nicht dokumentiert; Gruppenentscheid verzögert alle Folgeprozesse. |
| Änderung bei Skalierung | Ab mehreren Regionen: feste Quartalsplanung, Zuständigkeit je Region. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 6,9 Tage / 22 Tage / 58 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Kennzahlen und Annahmen auswerten | R5 Tim | intern (h) | – | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 2 | Abweichungen und Optionen mit Empfehlung aufbereiten | R6 Ben | intern (h) | 1 | 3,0 / 6,0 / 10,0 h | A-27 | alle |
| 3 | Warten bis zum nächsten Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 2 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 4 | Gruppenentscheid (Sitzung) | Gruppe | Echtzeit (h) | 3 | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 5 | Beschluss dokumentieren (Beschlussdatei, Abgabenplan) | R6 Ben | intern (h) | 4 | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 6 | Plan, Budget und Annahmenliste anpassen | R5 Tim | intern (h) | 5 | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 7 | Review durch zweite Person (Pull Request, Gruppenregel) | Reviewer | Frist/Wartezeit (KT) | 6 | 0,5 / 2,0 / 5,0 KT | A-28 | alle |

```mermaid
flowchart TD
    s1["1 Kennzahlen und Annahmen auswerten<br/><i>R5 Tim · 3,0 / 6,0 / 12,0 h</i>"]
    s2["2 Abweichungen und Optionen mit Empfehlung aufbereiten<br/><i>R6 Ben · 3,0 / 6,0 / 10,0 h</i>"]
    s3["3 Warten bis zum nächsten Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s4["4 Gruppenentscheid (Sitzung)<br/><i>Gruppe · 2,0 / 3,0 / 5,0 h</i>"]
    s5["5 Beschluss dokumentieren (Beschlussdatei, Abgabenplan)<br/><i>R6 Ben · 1,0 / 2,0 / 3,0 h</i>"]
    s6["6 Plan, Budget und Annahmenliste anpassen<br/><i>R5 Tim · 2,0 / 4,0 / 8,0 h</i>"]
    s7["7 Review durch zweite Person (Pull Request, Gruppenregel)<br/><i>Reviewer · 0,5 / 2,0 / 5,0 KT</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    class s1,s2,s5,s6 ki
    class s3,s7 kc
    class s4 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### M2

**M2 Planung, Budget und Finanzcontrolling**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · alle |
| Ziel | Ist-Zahlen, Budget und Liquidität monatlich abgleichen, Abweichungen früh melden. |
| Auslöser | Monatsende. |
| Ergebnis | Abweichungsbericht, freigegebene Gegenmaßnahmen, aktualisierte Liquiditätsvorschau. |
| Verantwortlich | R5 Tim · Entscheidung: Gruppe |
| Partner und Dritte | Steuerberatung (U5) |
| Schnittstellen zu | U5, K6, M1, M3 |
| Varianten (Wege) | 1) Standard |
| Kennzahlen (Qualität) | Bericht bis zum Zehnten des Folgemonats: 10. Kalendertag; Abweichung Ist zu Plan: Schwelle durch Gruppe |
| Risiken und Fehlerfälle | Liquiditätsengpass zu spät erkannt; Annahmen veralten. |
| Änderung bei Skalierung | Ab Skalierung: wöchentliches Cash-Reporting, Buchhaltung extern. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 6,3 Tage / 17,1 Tage / 41 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Ist-Zahlen erfassen (Zahlung, Kosten, Teamzeit) | R5 Tim | intern (h) | – | 3,0 / 5,0 / 8,0 h | A-27 | alle |
| 1b | Kennzahlen aus App und Backend exportieren | R1 Damian | intern (h) | – | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 2 | Abgleich mit Budget und Annahmen | R5 Tim | intern (h) | 1, 1b | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 3 | Liquiditäts- und Ergebnisvorschau | R5 Tim | intern (h) | 2 | 3,0 / 5,0 / 8,0 h | A-27 | alle |
| 4 | Abweichungsbericht erstellen | R5 Tim | intern (h) | 3 | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 5 | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 4 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 6 | Freigabe und Gegenmaßnahmen beschließen | Gruppe | Echtzeit (h) | 5 | 1,0 / 2,0 / 3,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Ist-Zahlen erfassen (Zahlung, Kosten, Teamzeit)<br/><i>R5 Tim · 3,0 / 5,0 / 8,0 h</i>"]
    s1b["1b Kennzahlen aus App und Backend exportieren<br/><i>R1 Damian · 1,0 / 2,0 / 4,0 h</i>"]
    s2["2 Abgleich mit Budget und Annahmen<br/><i>R5 Tim · 2,0 / 3,0 / 5,0 h</i>"]
    s3["3 Liquiditäts- und Ergebnisvorschau<br/><i>R5 Tim · 3,0 / 5,0 / 8,0 h</i>"]
    s4["4 Abweichungsbericht erstellen<br/><i>R5 Tim · 1,0 / 2,0 / 3,0 h</i>"]
    s5["5 Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s6["6 Freigabe und Gegenmaßnahmen beschließen<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i>"]
    s1 --> s2
    s1b --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    class s1,s1b,s2,s3,s4 ki
    class s5 kc
    class s6 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### M3

**M3 Qualitätsmanagement und kontinuierliche Verbesserung (PDCA)**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · alle |
| Ziel | Prozessqualität messen, Fehlerursachen beseitigen, Wirksamkeit prüfen (Regelkreis Plan–Do–Check–Act). |
| Auslöser | Monats- bzw. Quartalsende, schwerwiegender Fehler, Partnerabweichung. |
| Ergebnis | Maßnahmenliste mit Wirksamkeitsnachweis, aktualisierte Prozessbeschreibungen und Kennzahlen. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe |
| Partner und Dritte | Partner (Berichte) |
| Schnittstellen zu | alle Prozesse, M6, K7, K8 |
| Varianten (Wege) | 1) Standard |
| Kennzahlen (Qualität) | Anteil Maßnahmen mit Wirksamkeitsnachweis: Zielwert festlegen; Wiederholfehler: Trend fallend |
| Risiken und Fehlerfälle | Maßnahmen versanden; Kennzahlen nicht erhoben. |
| Änderung bei Skalierung | Ab Skalierung: eigene Qualitätsrolle, Auditplan (M6). |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 16,1 Tage / 39 Tage / 95 Tage (3,1 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Prozesskennzahlen erheben | R1 Damian | intern (h) | – | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 2 | Tickets, Reklamationen und Schäden auswerten | R3 Niclas | intern (h) | – | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 3 | Partner-Scorecards aktualisieren | R6 Ben | intern (h) | – | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 4 | Abweichungen und Fehlerschwerpunkte bestimmen | R6 Ben | intern (h) | 1, 2, 3 | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 5 | Ursachenanalyse (5-Why, Ishikawa) | R6 Ben | intern (h) | 4 | 3,0 / 5,0 / 8,0 h | A-27 | alle |
| 6 | Maßnahmen festlegen und Verantwortliche zuweisen | Gruppe | Echtzeit (h) | 5 | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 7 | Maßnahmen umsetzen | Verantwortliche | intern (h) | 6 | 4,0 / 12,0 / 24,0 h | A-27 | alle |
| 8 | Beobachtungszeitraum bis zur Wirksamkeitsprüfung | System | Frist/Wartezeit (KT) | 7 | 7,0 / 14,0 / 28,0 KT | A-28 | alle |
| 9 | Wirksamkeit prüfen und Review dokumentieren | R6 Ben | intern (h) | 8 | 2,0 / 3,0 / 5,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Prozesskennzahlen erheben<br/><i>R1 Damian · 2,0 / 4,0 / 6,0 h</i>"]
    s2["2 Tickets, Reklamationen und Schäden auswerten<br/><i>R3 Niclas · 2,0 / 4,0 / 6,0 h</i>"]
    s3["3 Partner-Scorecards aktualisieren<br/><i>R6 Ben · 2,0 / 4,0 / 6,0 h</i>"]
    s4["4 Abweichungen und Fehlerschwerpunkte bestimmen<br/><i>R6 Ben · 2,0 / 3,0 / 5,0 h</i>"]
    s5["5 Ursachenanalyse (5-Why, Ishikawa)<br/><i>R6 Ben · 3,0 / 5,0 / 8,0 h</i>"]
    s6["6 Maßnahmen festlegen und Verantwortliche zuweisen<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i>"]
    s7["7 Maßnahmen umsetzen<br/><i>Verantwortliche · 4,0 / 12,0 / 24,0 h</i>"]
    s8["8 Beobachtungszeitraum bis zur Wirksamkeitsprüfung<br/><i>System · 7,0 / 14,0 / 28,0 KT</i>"]
    s9["9 Wirksamkeit prüfen und Review dokumentieren<br/><i>R6 Ben · 2,0 / 3,0 / 5,0 h</i>"]
    s1 --> s4
    s2 --> s4
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    s8 --> s9
    class s1,s2,s3,s4,s5,s7,s9 ki
    class s6 ka
    class s8 kc
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s6,s5,s8,s9,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### M4

**M4 Risiko- und Compliance-Management**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · alle |
| Ziel | Risiken und Rechtsänderungen (Eichrecht, DSGVO, Zahlung, Verpackung) laufend erkennen und bewerten. |
| Auslöser | Quartalsende, Gesetzesänderung, Vorfall. |
| Ergebnis | Risikoliste, Maßnahmen, Rechtsgutachten bei Bedarf. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe |
| Partner und Dritte | Kanzlei |
| Schnittstellen zu | M1, M3, U3, U4, U7 |
| Varianten (Wege) | 1) Intern; 2) Mit externer Rechtsprüfung |
| Kennzahlen (Qualität) | Risiken mit Maßnahme und Verantwortlichem: 100 %; Rechtsänderungen bearbeitet innerhalb: Zielwert festlegen |
| Risiken und Fehlerfälle | Rechtsänderung übersehen; Risiken ohne Verantwortlichen. |
| Änderung bei Skalierung | Ab Skalierung: externer Compliance-Beauftragter prüfen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 3,6 Tage / 11,5 Tage / 27 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Risikoinventur aktualisieren | R6 Ben | intern (h) | – | 3,0 / 5,0 / 8,0 h | A-27 | alle |
| 2 | Rechts- und Regeländerungen beobachten | R6 Ben | intern (h) | – | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 3 | Eintrittswahrscheinlichkeit und Auswirkung bewerten | R6 Ben | intern (h) | 1, 2 | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 4 | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 3 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 5 | Abgleich in der Gruppe | Gruppe | Echtzeit (h) | 4 | 2,0 / 3,0 / 4,0 h | A-27 | alle |
| 6 | Rechtsprüfung beauftragen | R6 Ben | intern (h) | 5 | 1,0 / 2,0 / 4,0 h | A-27 | Mit externer Rechtsprüfung |
| 7 | Externe Rechtsprüfung | Kanzlei | extern (AT) | 6 | 3,0 / 7,0 / 15,0 AT | A-29 | Mit externer Rechtsprüfung |
| 8 | Ergebnis einarbeiten | R6 Ben | intern (h) | 7 | 1,0 / 2,0 / 4,0 h | A-27 | Mit externer Rechtsprüfung |

```mermaid
flowchart TD
    s1["1 Risikoinventur aktualisieren<br/><i>R6 Ben · 3,0 / 5,0 / 8,0 h</i>"]
    s2["2 Rechts- und Regeländerungen beobachten<br/><i>R6 Ben · 2,0 / 4,0 / 8,0 h</i>"]
    s3["3 Eintrittswahrscheinlichkeit und Auswirkung bewerten<br/><i>R6 Ben · 2,0 / 4,0 / 6,0 h</i>"]
    s4["4 Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s5["5 Abgleich in der Gruppe<br/><i>Gruppe · 2,0 / 3,0 / 4,0 h</i>"]
    s6["6 Rechtsprüfung beauftragen<br/><i>R6 Ben · 1,0 / 2,0 / 4,0 h</i><br/><b>nur: Mit externer Rechtsprüfung</b>"]
    s7["7 Externe Rechtsprüfung<br/><i>Kanzlei · 3,0 / 7,0 / 15,0 AT</i><br/><b>nur: Mit externer Rechtsprüfung</b>"]
    s8["8 Ergebnis einarbeiten<br/><i>R6 Ben · 1,0 / 2,0 / 4,0 h</i><br/><b>nur: Mit externer Rechtsprüfung</b>"]
    s1 --> s3
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    class s1,s2,s3,s6,s8 ki
    class s4 kc
    class s5 ka
    class s7 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s4,s1,s5 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### M5

**M5 Partnerauswahl und Onboarding in die Prozesse**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · Aufbau, Pilot, Skalierung |
| Ziel | Für jede Partnergruppe einen geeigneten Partner nach festen Kriterien wählen, vertraglich binden (SLA, Datenschutz, Exit) und in unsere Prozesse einbauen. |
| Auslöser | Neuer Bedarf, Partnerwechsel (M7), Ergebnis aus M6. |
| Ergebnis | Unterzeichneter Vertrag mit SLA und AVV, getestete Schnittstelle, Freigabe für den Betrieb, Eintrag in die Partnerliste. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe |
| Partner und Dritte | Technik, Hardware, Abwicklung, Vertrieb/Service, Beratung |
| Schnittstellen zu | M6, M7, U3, K2, K6, K13, K14 |
| Varianten (Wege) | 1) Technik (Agentur, Hosting); 2) Hardware (Fertiger, Prüfstelle); 3) Abwicklung (Zahlung, Fulfillment, Versicherer); 4) Vertrieb/Service (Installateur, Stadtwerk, Hausverwaltung); 5) Beratung (Kanzlei, Steuer, Datenschutz) |
| Kennzahlen (Qualität) | Dauer von Bedarf bis Freigabe: Vorschlag ≤ 85 Tage (2,8 Mon.) (realistisch, normal, Variante „Technik“); Partner mit vollständigem Vertrag, SLA und AVV: 100 % |
| Risiken und Fehlerfälle | Abhängigkeit von einem Partner; Vertrag ohne Exit-Regelung; Schnittstelle nicht getestet. |
| Änderung bei Skalierung | Ab Skalierung: Zweitpartner je kritischer Funktion (Zahlung, Fertigung, Hosting). |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 32 Tage / 85 Tage (2,8 Mon.) / 228 Tage (7,5 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Bedarf, Anforderungen und K.-o.-Kriterien festlegen | Fachrolle | intern (h) | – | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 2 | Marktsondierung und Longlist | Fachrolle | intern (h) | 1 | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 3 | Angebote bei mindestens zwei bis drei Partnern anfragen | Fachrolle | intern (h) | 2 | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 4 | Wartezeit auf Angebote | Partner | extern (AT) | 3 | 3,0 / 7,0 / 15,0 AT | A-29 | alle |
| 5 | Bewertung mit Scorecard (Qualität, Kosten, Risiko, Exit) | Fachrolle | intern (h) | 4 | 3,0 / 5,0 / 8,0 h | A-27 | alle |
| 6 | Due Diligence: Rechtsprüfung (AVV, Haftung, Lizenzen, Quellcode-Rechte) | R6 Ben | intern (h) | 5 | 3,0 / 5,0 / 8,0 h | A-27 | alle |
| 6b | Referenz, Muster oder Sandbox-Test | Fachrolle | intern (h) | 5 | 6,0 / 12,0 / 24,0 h | A-27 | Abwicklung, Hardware, Technik, Vertrieb/Service |
| 7 | Vertrag und SLA verhandeln | R6 Ben | intern (h) | 6, 6b | 6,0 / 12,0 / 24,0 h | A-27 | alle |
| 7b | Vertragsprüfung durch Kanzlei | Kanzlei | extern (AT) | 7 | 3,0 / 7,0 / 15,0 AT | A-29 | alle |
| 8 | Warten bis zum Gruppentermin (Freigabe) | Gruppe | Frist/Wartezeit (KT) | 7b | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 9 | Unterzeichnung durch beide Seiten | Partner | extern (AT) | 8 | 1,0 / 3,0 / 7,0 AT | A-29 | alle |
| 10 | Zugänge, Schnittstelle und Schulung einrichten | R1/R2 | intern (h) | 9 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 10b | Identitäts- und Kontoprüfung beim Partner (KYC), Konto-Freischaltung | Partner | extern (AT) | 9 | 3,0 / 7,0 / 14,0 AT | A-29 | Abwicklung |
| 11 | Testlauf im Echtbetrieb (Pilotlauf mit Messung der SLA-Werte) | Fachrolle | intern (h) | 10, 10b | 4,0 / 8,0 / 16,0 h | A-27 | Abwicklung, Hardware, Technik, Vertrieb/Service |
| 12 | Freigabe Produktivbetrieb und Eintrag in die Partnerliste | Gruppe | Echtzeit (h) | 11, 10, 10b | 1,0 / 2,0 / 3,0 h | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Bedarf, Anforderungen und K.-o.-Kriterien festlegen<br/><i>Fachrolle · 4,0 / 8,0 / 16,0 h</i>"]
    s2["2 Marktsondierung und Longlist<br/><i>Fachrolle · 3,0 / 6,0 / 12,0 h</i>"]
    s3["3 Angebote bei mindestens zwei bis drei Partnern anfragen<br/><i>Fachrolle · 2,0 / 3,0 / 5,0 h</i>"]
    s4["4 Wartezeit auf Angebote<br/><i>Partner · 3,0 / 7,0 / 15,0 AT</i>"]
    s5["5 Bewertung mit Scorecard (Qualität, Kosten, Risiko, Exit)<br/><i>Fachrolle · 3,0 / 5,0 / 8,0 h</i>"]
    s6["6 Due Diligence: Rechtsprüfung (AVV,<br/>Haftung, Lizenzen, Quellcode-Rechte)<br/><i>R6 Ben · 3,0 / 5,0 / 8,0 h</i>"]
    s6b["6b Referenz, Muster oder Sandbox-Test<br/><i>Fachrolle · 6,0 / 12,0 / 24,0 h</i><br/><b>nur: Abwicklung, Hardware, Technik, Vertrieb/Service</b>"]
    s7["7 Vertrag und SLA verhandeln<br/><i>R6 Ben · 6,0 / 12,0 / 24,0 h</i>"]
    s7b["7b Vertragsprüfung durch Kanzlei<br/><i>Kanzlei · 3,0 / 7,0 / 15,0 AT</i>"]
    s8["8 Warten bis zum Gruppentermin (Freigabe)<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s9["9 Unterzeichnung durch beide Seiten<br/><i>Partner · 1,0 / 3,0 / 7,0 AT</i>"]
    s10["10 Zugänge, Schnittstelle und Schulung einrichten<br/><i>R1/R2 · 4,0 / 8,0 / 16,0 h</i>"]
    s10b["10b Identitäts- und Kontoprüfung<br/>beim Partner (KYC),<br/>Konto-Freischaltung<br/><i>Partner · 3,0 / 7,0 / 14,0 AT</i><br/><b>nur: Abwicklung</b>"]
    s11["11 Testlauf im Echtbetrieb (Pilotlauf mit Messung der SLA-Werte)<br/><i>Fachrolle · 4,0 / 8,0 / 16,0 h</i><br/><b>nur: Abwicklung, Hardware, Technik, Vertrieb/Service</b>"]
    s12["12 Freigabe Produktivbetrieb und Eintrag in die Partnerliste<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s5 --> s6b
    s6 --> s7
    s6b --> s7
    s7 --> s7b
    s7b --> s8
    s8 --> s9
    s9 --> s10
    s9 --> s10b
    s10 --> s11
    s10b --> s11
    s11 --> s12
    s10 --> s12
    s10b --> s12
    class s1,s2,s3,s5,s6,s6b,s7,s10,s11 ki
    class s4,s7b,s9,s10b ke
    class s8 kc
    class s12 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s7b,s1,s12,s2,s5,s6b,s8,s9,s4,s11,s10,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### M6

**M6 Partner-Monitoring, Audit und Eskalation**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · Pilot, Skalierung |
| Ziel | Leistung der Partner laufend messen, Abweichungen klären, bei Bedarf eskalieren und auditieren. |
| Auslöser | Quartalsende, SLA-Verletzung, Beschwerde. |
| Ergebnis | Partner-Scorecard, Maßnahmenplan, Auditbericht, ggf. vertragliche Maßnahme. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe |
| Partner und Dritte | alle Partner |
| Schnittstellen zu | M3, M5, M7, U7 |
| Varianten (Wege) | 1) Regelreview; 2) Abweichung mit Eskalation; 3) Jahresaudit vor Ort |
| Kennzahlen (Qualität) | Partner mit Review im letzten Quartal: 100 %; SLA-Verletzungen mit Maßnahme: 100 % |
| Risiken und Fehlerfälle | Reviews fallen aus; keine Konsequenz bei Verstößen. |
| Änderung bei Skalierung | Ab Skalierung: Audit je kritischem Partner jährlich. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 5,8 Tage / 14,5 Tage / 32 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Leistungsdaten sammeln (SLA-Berichte, Tickets, Lieferzeiten) | R6 Ben | intern (h) | – | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 2 | Scorecard auswerten (Ampel je Kennzahl) | R6 Ben | intern (h) | 1 | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 3 | Termin mit Partner abstimmen | Partner | Frist/Wartezeit (KT) | 2 | 3,0 / 7,0 / 14,0 KT | A-29 | alle |
| 4 | Partnergespräch (Review) | R6 Ben | Echtzeit (h) | 3 | 1,0 / 1,5 / 2,0 h | A-27 | alle |
| 5 | Maßnahmenplan vereinbaren | R6 Ben | intern (h) | 4 | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 6 | Umsetzungsfrist des Partners | Partner | Frist/Wartezeit (KT) | 5 | 14,0 / 30,0 / 60,0 KT | A-29 | Abweichung mit Eskalation |
| 7 | Nachprüfung der Maßnahmen | R6 Ben | intern (h) | 6 | 1,0 / 2,0 / 3,0 h | A-27 | Abweichung mit Eskalation |
| 8 | Eskalation in der Gruppe (Termin und Beschluss) | Gruppe | Frist/Wartezeit (KT) | 7 | 0,0 / 3,0 / 7,0 KT | A-28 | Abweichung mit Eskalation |
| 9 | Vertragliche Maßnahme (Abmahnung, Vertragsstrafe, Kündigung; → M7) | R6 Ben | intern (h) | 8 | 3,0 / 6,0 / 12,0 h | A-27 | Abweichung mit Eskalation |
| 10 | Audit planen (Umfang, Checkliste) | R6 Ben | intern (h) | 2 | 2,0 / 4,0 / 6,0 h | A-27 | Jahresaudit vor Ort |
| 11 | Ankündigung und Terminabstimmung (Auditrecht im Vertrag) | Partner | Frist/Wartezeit (KT) | 10 | 7,0 / 14,0 / 28,0 KT | A-29 | Jahresaudit vor Ort |
| 12 | Audit durchführen | R6/R1 | intern (h) | 11 | 4,0 / 8,0 / 16,0 h | A-27 | Jahresaudit vor Ort |
| 13 | Auditbericht erstellen | R6 Ben | intern (h) | 12 | 3,0 / 5,0 / 8,0 h | A-27 | Jahresaudit vor Ort |
| 14 | Frist zur Behebung der Abweichungen | Partner | Frist/Wartezeit (KT) | 13 | 14,0 / 30,0 / 60,0 KT | A-29 | Jahresaudit vor Ort |

```mermaid
flowchart TD
    s1["1 Leistungsdaten sammeln (SLA-Berichte, Tickets, Lieferzeiten)<br/><i>R6 Ben · 2,0 / 4,0 / 6,0 h</i>"]
    s2["2 Scorecard auswerten (Ampel je Kennzahl)<br/><i>R6 Ben · 1,0 / 2,0 / 3,0 h</i>"]
    s3["3 Termin mit Partner abstimmen<br/><i>Partner · 3,0 / 7,0 / 14,0 KT</i>"]
    s4["4 Partnergespräch (Review)<br/><i>R6 Ben · 1,0 / 1,5 / 2,0 h</i>"]
    s5["5 Maßnahmenplan vereinbaren<br/><i>R6 Ben · 1,0 / 2,0 / 4,0 h</i>"]
    s6["6 Umsetzungsfrist des Partners<br/><i>Partner · 14,0 / 30,0 / 60,0 KT</i><br/><b>nur: Abweichung mit Eskalation</b>"]
    s7["7 Nachprüfung der Maßnahmen<br/><i>R6 Ben · 1,0 / 2,0 / 3,0 h</i><br/><b>nur: Abweichung mit Eskalation</b>"]
    s8["8 Eskalation in der Gruppe (Termin und Beschluss)<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i><br/><b>nur: Abweichung mit Eskalation</b>"]
    s9["9 Vertragliche Maßnahme (Abmahnung, Vertragsstrafe, Kündigung; → M7)<br/><i>R6 Ben · 3,0 / 6,0 / 12,0 h</i><br/><b>nur: Abweichung mit Eskalation</b>"]
    s10["10 Audit planen (Umfang, Checkliste)<br/><i>R6 Ben · 2,0 / 4,0 / 6,0 h</i><br/><b>nur: Jahresaudit vor Ort</b>"]
    s11["11 Ankündigung und Terminabstimmung (Auditrecht im Vertrag)<br/><i>Partner · 7,0 / 14,0 / 28,0 KT</i><br/><b>nur: Jahresaudit vor Ort</b>"]
    s12["12 Audit durchführen<br/><i>R6/R1 · 4,0 / 8,0 / 16,0 h</i><br/><b>nur: Jahresaudit vor Ort</b>"]
    s13["13 Auditbericht erstellen<br/><i>R6 Ben · 3,0 / 5,0 / 8,0 h</i><br/><b>nur: Jahresaudit vor Ort</b>"]
    s14["14 Frist zur Behebung der Abweichungen<br/><i>Partner · 14,0 / 30,0 / 60,0 KT</i><br/><b>nur: Jahresaudit vor Ort</b>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    s8 --> s9
    s2 --> s10
    s10 --> s11
    s11 --> s12
    s12 --> s13
    s13 --> s14
    class s1,s2,s5,s7,s9,s10,s12,s13 ki
    class s3,s6,s8,s11,s14 kc
    class s4 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s2,s5,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### M7

**M7 Partnerwechsel und Exit**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Führung · Pilot, Skalierung |
| Ziel | Einen Partner geordnet ersetzen oder bei Ausfall schnell auf Ersatz umstellen, ohne Daten, Rechte oder Bestände zu verlieren. |
| Auslöser | Kündigung, Insolvenz, Dauer-Abweichung (M6), strategischer Wechsel. |
| Ergebnis | Ersatzpartner produktiv, Daten und Rechte gesichert, Löschbestätigung des alten Partners. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe |
| Partner und Dritte | alter und neuer Partner |
| Schnittstellen zu | M5, M6, U7, K2, K6 |
| Varianten (Wege) | 1) Geplant (mit Frist); 2) Notfall (Partnerausfall) |
| Kennzahlen (Qualität) | Datenverlust bei Wechsel: 0; Umschaltzeit im Notfall: Vorschlag ≤ 46 Tage (realistisch, normal, Variante „Geplant“) |
| Risiken und Fehlerfälle | Daten oder Quellcode nicht herausgegeben; Ersatz nicht vorbereitet. |
| Änderung bei Skalierung | Ab Skalierung: Zweitpartner vorab qualifizieren (warm standby). |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 20 Tage / 46 Tage / 131 Tage (4,3 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Auslöser feststellen und Betroffenheit bewerten | R6 Ben | intern (h) | – | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 2 | Exit-Plan aktivieren: Daten, Quellcode, Rechte, Bestände sichern | R6 Ben | intern (h) | 1 | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 3 | Ersatzpartner suchen und beauftragen (Kurzverfahren nach M5) | R6 Ben | intern (h) | 1 | 8,0 / 16,0 / 32,0 h | A-27 | alle |
| 4 | Kündigungsfrist und Übergangszeit | alter Partner | Frist/Wartezeit (KT) | 2 | 14,0 / 30,0 / 90,0 KT | A-29 | Geplant |
| 5 | Datenübergabe und Migration | alter Partner | extern (AT) | 2 | 3,0 / 7,0 / 20,0 AT | A-29 | alle |
| 6 | Parallelbetrieb und Test | R1/R2 | intern (h) | 3, 5 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 7 | Umschalten auf den Ersatzpartner | R1 Damian | intern (h) | 6 | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 8 | Löschbestätigung des alten Partners (Art. 28 Abs. 3 DSGVO) | alter Partner | extern (AT) | 7, 4 | 2,0 / 5,0 / 10,0 AT | Q-14+A-29 | Geplant |
| 9 | Abschlussdokumentation und Lessons Learned (→ M3) | R6 Ben | intern (h) | 7, 8 | 1,0 / 2,0 / 3,0 h | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Auslöser feststellen und Betroffenheit bewerten<br/><i>R6 Ben · 1,0 / 2,0 / 4,0 h</i>"]
    s2["2 Exit-Plan aktivieren: Daten, Quellcode, Rechte, Bestände sichern<br/><i>R6 Ben · 3,0 / 6,0 / 12,0 h</i>"]
    s3["3 Ersatzpartner suchen und beauftragen (Kurzverfahren nach M5)<br/><i>R6 Ben · 8,0 / 16,0 / 32,0 h</i>"]
    s4["4 Kündigungsfrist und Übergangszeit<br/><i>alter Partner · 14,0 / 30,0 / 90,0 KT</i><br/><b>nur: Geplant</b>"]
    s5["5 Datenübergabe und Migration<br/><i>alter Partner · 3,0 / 7,0 / 20,0 AT</i>"]
    s6["6 Parallelbetrieb und Test<br/><i>R1/R2 · 4,0 / 8,0 / 16,0 h</i>"]
    s7["7 Umschalten auf den Ersatzpartner<br/><i>R1 Damian · 1,0 / 2,0 / 4,0 h</i>"]
    s8["8 Löschbestätigung des alten Partners (Art. 28 Abs. 3 DSGVO)<br/><i>alter Partner · 2,0 / 5,0 / 10,0 AT</i><br/><b>nur: Geplant</b>"]
    s9["9 Abschlussdokumentation und Lessons Learned (→ M3)<br/><i>R6 Ben · 1,0 / 2,0 / 3,0 h</i>"]
    s1 --> s2
    s1 --> s3
    s2 --> s4
    s2 --> s5
    s3 --> s6
    s5 --> s6
    s6 --> s7
    s7 --> s8
    s4 --> s8
    s7 --> s9
    s8 --> s9
    class s1,s2,s3,s6,s7,s9 ki
    class s4 kc
    class s5,s8 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s1,s2,s8,s9,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K1

**K1 Anbieter-Akquise (Kontakt bis Vorregistrierung)**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Aufbau, Pilot, Skalierung |
| Ziel | Wallbox-Besitzer (Schwerpunkt PV) ansprechen, informieren und zur Registrierung bewegen. |
| Auslöser | Neuer Kontakt (Direktansprache, Partnerempfehlung, Empfehlung eines Anbieters). |
| Ergebnis | Interessent mit Vorregistrierung oder Registrierung, geprüfte Wallbox (Kompatibilität), erfasste Kennzahlen. |
| Verantwortlich | R3 Niclas · Entscheidung: R3 |
| Partner und Dritte | PV-Installateure, Hausverwaltungen, Stadtwerke (Kandidaten) |
| Schnittstellen zu | K2, K12, K16, M5 |
| Varianten (Wege) | 1) Direktansprache; 2) Partnerempfehlung; 3) Online oder Empfehlung |
| Kennzahlen (Qualität) | Anteil Interessierter an Erreichten (Konversion): im Pilot messen; Zeit von Erstkontakt bis Registrierung: Vorschlag ≤ 12,6 Tage (realistisch, normal, Variante „Direktansprache“) |
| Risiken und Fehlerfälle | Aussagen zu Einnahmen oder Funktion ohne Beleg; Datenschutz bei Kontaktlisten. |
| Änderung bei Skalierung | Ab Skalierung: Online-Anmeldung als Hauptweg, Partnerkanäle ausbauen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 4,1 Tage / 12,6 Tage / 34 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 0 | Partner übergibt Kontakt (mit Einwilligung des Interessenten) | Partner | extern (AT) | – | 1,0 / 3,0 / 7,0 AT | A-29 | Partnerempfehlung |
| 1 | Erstkontakt herstellen | R3 Niclas | intern (h) | 0 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 2 | Antwort des Interessenten abwarten | Anbieter | Frist/Wartezeit (KT) | 1 | 1,0 / 3,0 / 7,0 KT | A-32 | alle |
| 3 | Informationsgespräch (Haftung, Steuern, Technik, Gadget, Pfand) | R3 Niclas | intern (h) | 2 | 1,0 / 1,5 / 2,0 h | A-27 | alle |
| 4 | Bedenkzeit des Interessenten | Anbieter | Frist/Wartezeit (KT) | 3 | 2,0 / 7,0 / 21,0 KT | A-32 | alle |
| 5 | Kompatibilitätsprüfung der Wallbox (Modell, Schnittstelle) | R1 Damian | intern (h) | 3 | 0,25 / 0,50 / 1,5 h | A-27 | alle |
| 6 | Vorregistrierung oder Registrierung in der App | Anbieter | Echtzeit (h) | 4, 5 | 6 / 15 / 30 min | A-27 | alle |
| 7 | Ergebnis erfassen (Liste, Trichterkennzahl) | R3 Niclas | intern (h) | 6 | 0,10 / 0,25 / 0,50 h | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s0["0 Partner übergibt Kontakt (mit Einwilligung des Interessenten)<br/><i>Partner · 1,0 / 3,0 / 7,0 AT</i><br/><b>nur: Partnerempfehlung</b>"]
    s1["1 Erstkontakt herstellen<br/><i>R3 Niclas · 0,50 / 1,0 / 2,0 h</i>"]
    s2["2 Antwort des Interessenten abwarten<br/><i>Anbieter · 1,0 / 3,0 / 7,0 KT</i>"]
    s3["3 Informationsgespräch (Haftung, Steuern, Technik, Gadget, Pfand)<br/><i>R3 Niclas · 1,0 / 1,5 / 2,0 h</i>"]
    s4["4 Bedenkzeit des Interessenten<br/><i>Anbieter · 2,0 / 7,0 / 21,0 KT</i>"]
    s5["5 Kompatibilitätsprüfung der Wallbox (Modell, Schnittstelle)<br/><i>R1 Damian · 0,25 / 0,50 / 1,5 h</i>"]
    s6["6 Vorregistrierung oder Registrierung in der App<br/><i>Anbieter · 6 / 15 / 30 min</i>"]
    s7["7 Ergebnis erfassen (Liste, Trichterkennzahl)<br/><i>R3 Niclas · 0,10 / 0,25 / 0,50 h</i>"]
    s0 --> s1
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s3 --> s5
    s4 --> s6
    s5 --> s6
    s6 --> s7
    class s0 ke
    class s1,s3,s5,s7 ki
    class s2,s4 kc
    class s6 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K2

**K2 Anbieter-Onboarding und Gadget-Lieferung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Einen registrierten Anbieter bis zur Freischaltung im Radar führen: Konto, Pfand, Gadget, Einrichtung, Test. |
| Auslöser | Registrierung eines Anbieters. |
| Ergebnis | Aktiver Anbieter im Radar mit funktionierendem Gadget, geprüfter Verbindung und hinterlegtem Auszahlungskonto. |
| Verantwortlich | R2 Jannik · Entscheidung: R2 (Logistik), R1 (Technik) |
| Partner und Dritte | Zahlungsdienstleister, Fulfillment, Paketdienst, Wallbox-Hersteller, Elektriker |
| Schnittstellen zu | K1, K6, K7, K10, K11, K15, M5 |
| Varianten (Wege) | 1) A Selbstinstallation (offene Schnittstelle); 2) B Schnittstelle beim Hersteller freischalten lassen; 3) C Einbau durch Elektriker (Zähler im Stromkreis) |
| Kennzahlen (Qualität) | Zeit von Registrierung bis Aktivierung: Vorschlag ≤ 6,7 Tage (realistisch, normal, Variante „A Selbstinstallation“); Anteil Registrierter, die aktiv werden (Aktivitätsquote): im Pilot messen; Fehlerquote Einrichtung: Zielwert festlegen |
| Risiken und Fehlerfälle | Gadget nicht zugelassen oder nicht kompatibel; Pfand-Zahlung scheitert; Gadget kommt an, wird aber nie aktiv (gebundenes Kapital). |
| Änderung bei Skalierung | Ab Skalierung: Gadget direkt im Wallbox-Handel oder beim Installateur, Regionallager. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 2,3 Tage / 6,7 Tage / 16,3 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Registrierung in der App (Konto, E-Mail-Bestätigung) | Anbieter | Echtzeit (h) | – | 6 / 12 / 30 min | A-27 | alle |
| 2 | Vertrag, AGB, Datenschutz akzeptieren; Wallbox-Modell angeben | Anbieter | Echtzeit (h) | 1 | 6 / 12 / 24 min | A-27 | alle |
| 3 | Identitäts- und Kontoprüfung beim Zahlungsdienstleister (KYC) | Zahlungsdienstleister | extern (AT) | 2 | 0,1 / 1,0 / 3,0 AT | A-29 | alle |
| 4 | Pfand zahlen | Anbieter | Echtzeit (h) | 2 | 3 / 6 / 18 min | A-27 | alle |
| 5 | Bestellung an Fulfillment übergeben | System | Echtzeit (h) | 4 | 1 / 3 / 12 min | A-27 | alle |
| 6 | Kommissionierung und Verpackung | Fulfillment | extern (AT) | 5 | 0,5 / 1,0 / 2,0 AT | A-29 | alle |
| 7 | Versand und Zustellung | Paketdienst | extern (AT) | 6 | 1,0 / 2,0 / 3,0 AT | A-30 | alle |
| 8b | Schnittstelle beim Wallbox-Hersteller freischalten lassen (parallel zu 5 bis 7) | Hersteller | extern (AT) | 2 | 2,0 / 5,0 / 10,0 AT | A-29 | B Schnittstelle beim Hersteller freischalten lassen |
| 8c | Elektriker-Termin und Einbau | Elektriker | extern (AT) | 7 | 3,0 / 8,0 / 15,0 AT | A-29 | C Einbau durch Elektriker |
| 8d | Anbieter findet Zeit für die Einrichtung | Anbieter | Frist/Wartezeit (KT) | 7 | 0,0 / 2,0 / 7,0 KT | A-32 | A Selbstinstallation, B Schnittstelle beim Hersteller freischalten lassen |
| 9 | Einrichtung (Gadget einstecken, koppeln, App-Anleitung) | Anbieter | Echtzeit (h) | 8b, 8c, 8d | 0,25 / 0,50 / 1,5 h | A-32 | alle |
| 10 | Verbindungs- und Messtest (automatisch) | System | Echtzeit (h) | 9 | 3 / 6 / 30 min | A-27 | alle |
| 11 | Prüfung durch Support (Stichprobe, bei Fehler Ferndiagnose) | R1 Damian | intern (h) | 10 | 0,25 / 0,50 / 1,5 h | A-27 | alle |
| 12 | Zeitfenster festlegen und Testladevorgang | Anbieter | Echtzeit (h) | 11 | 0,25 / 0,50 / 1,0 h | A-32 | alle |
| 13 | Aktivierung im Radar | System | Echtzeit (h) | 12, 3 | 1 / 3 / 6 min | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Registrierung in der App (Konto, E-Mail-Bestätigung)<br/><i>Anbieter · 6 / 12 / 30 min</i>"]
    s2["2 Vertrag, AGB, Datenschutz akzeptieren; Wallbox-Modell angeben<br/><i>Anbieter · 6 / 12 / 24 min</i>"]
    s3["3 Identitäts- und Kontoprüfung beim Zahlungsdienstleister (KYC)<br/><i>Zahlungsdienstleister · 0,1 / 1,0 / 3,0 AT</i>"]
    s4["4 Pfand zahlen<br/><i>Anbieter · 3 / 6 / 18 min</i>"]
    s5["5 Bestellung an Fulfillment übergeben<br/><i>System · 1 / 3 / 12 min</i>"]
    s6["6 Kommissionierung und Verpackung<br/><i>Fulfillment · 0,5 / 1,0 / 2,0 AT</i>"]
    s7["7 Versand und Zustellung<br/><i>Paketdienst · 1,0 / 2,0 / 3,0 AT</i>"]
    s8b["8b Schnittstelle beim<br/>Wallbox-Hersteller freischalten<br/>lassen (parallel zu 5 bis 7)<br/><i>Hersteller · 2,0 / 5,0 / 10,0 AT</i><br/><b>nur: B Schnittstelle beim Hersteller freischalten lassen</b>"]
    s8c["8c Elektriker-Termin und Einbau<br/><i>Elektriker · 3,0 / 8,0 / 15,0 AT</i><br/><b>nur: C Einbau durch Elektriker</b>"]
    s8d["8d Anbieter findet Zeit für die Einrichtung<br/><i>Anbieter · 0,0 / 2,0 / 7,0 KT</i><br/><b>nur: A Selbstinstallation, B Schnittstelle beim Hersteller freischalten lassen</b>"]
    s9["9 Einrichtung (Gadget einstecken, koppeln, App-Anleitung)<br/><i>Anbieter · 0,25 / 0,50 / 1,5 h</i>"]
    s10["10 Verbindungs- und Messtest (automatisch)<br/><i>System · 3 / 6 / 30 min</i>"]
    s11["11 Prüfung durch Support (Stichprobe, bei Fehler Ferndiagnose)<br/><i>R1 Damian · 0,25 / 0,50 / 1,5 h</i>"]
    s12["12 Zeitfenster festlegen und Testladevorgang<br/><i>Anbieter · 0,25 / 0,50 / 1,0 h</i>"]
    s13["13 Aktivierung im Radar<br/><i>System · 1 / 3 / 6 min</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s2 --> s8b
    s7 --> s8c
    s7 --> s8d
    s8b --> s9
    s8c --> s9
    s8d --> s9
    s9 --> s10
    s10 --> s11
    s11 --> s12
    s12 --> s13
    s3 --> s13
    class s1,s2,s4,s5,s9,s10,s12,s13 ka
    class s3,s6,s7,s8b,s8c ke
    class s8d kc
    class s11 ki
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s1,s6,s12,s2,s5,s9,s4,s8d,s10,s11,s13,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K3

**K3 Fahrer-Onboarding**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Einen Fahrer bis zur ersten Suche führen: App, Konto, Zahlungsmittel, Hinweise zu Preis und Gebühren. |
| Auslöser | Download der App. |
| Ergebnis | Registrierter Fahrer mit gültigem Zahlungsmittel. |
| Verantwortlich | R1 Damian · Entscheidung: R1 |
| Partner und Dritte | Zahlungsdienstleister, App-Stores |
| Schnittstellen zu | K4, K6, K16 |
| Varianten (Wege) | 1) Karte; 2) SEPA-Lastschrift |
| Kennzahlen (Qualität) | Abbruchquote im Onboarding: im Pilot messen; Zeit bis zur ersten Suche: Vorschlag ≤ 30 min (realistisch, normal, Variante „Karte“) |
| Risiken und Fehlerfälle | Zahlungsmittel wird abgelehnt; Datenschutz-Einwilligung unklar. |
| Änderung bei Skalierung | Ab Skalierung: Anmeldung über Dritt-Login prüfen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 15 min / 30 min / 1,5 h (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | App laden und installieren | Fahrer | Echtzeit (h) | – | 3 / 6 / 18 min | A-27 | alle |
| 2 | Registrierung und Verifikation (E-Mail, Telefon) | Fahrer | Echtzeit (h) | 1 | 3 / 6 / 18 min | A-27 | alle |
| 3 | Zahlungsmittel hinterlegen (Karte mit 3-D-Secure) | Fahrer | Echtzeit (h) | 2 | 3 / 6 / 30 min | A-27 | Karte |
| 3b | SEPA-Mandat erteilen | Fahrer | Echtzeit (h) | 2 | 6 / 12 / 30 min | A-27 | SEPA-Lastschrift |
| 4 | Hinweise zu Preis, Reservierungsgebühr und Pfandregeln bestätigen | Fahrer | Echtzeit (h) | 3, 3b | 3 / 6 / 12 min | A-27 | alle |
| 5 | Erste Suche im Radar | Fahrer | Echtzeit (h) | 4 | 3 / 6 / 15 min | A-27 | alle |

```mermaid
flowchart TD
    s1["1 App laden und installieren<br/><i>Fahrer · 3 / 6 / 18 min</i>"]
    s2["2 Registrierung und Verifikation (E-Mail, Telefon)<br/><i>Fahrer · 3 / 6 / 18 min</i>"]
    s3["3 Zahlungsmittel hinterlegen (Karte mit 3-D-Secure)<br/><i>Fahrer · 3 / 6 / 30 min</i><br/><b>nur: Karte</b>"]
    s3b["3b SEPA-Mandat erteilen<br/><i>Fahrer · 6 / 12 / 30 min</i><br/><b>nur: SEPA-Lastschrift</b>"]
    s4["4 Hinweise zu Preis, Reservierungsgebühr und Pfandregeln bestätigen<br/><i>Fahrer · 3 / 6 / 12 min</i>"]
    s5["5 Erste Suche im Radar<br/><i>Fahrer · 3 / 6 / 15 min</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s3b
    s3 --> s4
    s3b --> s4
    s4 --> s5
    class s1,s2,s3,s3b,s4,s5 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s2,s5,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K4

**K4 Reservierung und Ladevorgang**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Einem Fahrer ein verlässliches, reserviertes Ladefenster bieten und den Ladevorgang korrekt messen. |
| Auslöser | Fahrer sucht eine Wallbox. |
| Ergebnis | Abgeschlossener Ladevorgang mit Messdaten und Beleg, Abrechnung ausgelöst. |
| Verantwortlich | R1 Damian · Entscheidung: R1 |
| Partner und Dritte | Zahlungsdienstleister, Wallbox-Hersteller (Schnittstelle) |
| Schnittstellen zu | K3, K5, K6, K7 |
| Varianten (Wege) | 1) Standard; 2) Wallbox nicht verfügbar (Alternative) |
| Kennzahlen (Qualität) | Anteil erfolgreicher Reservierungen: im Pilot messen; Gadget-Startfehler je 100 Ladevorgänge: Zielwert festlegen |
| Risiken und Fehlerfälle | Gadget startet nicht; Wallbox blockiert; Messdaten fehlen (Eichrecht). |
| Änderung bei Skalierung | Ab Skalierung: Echtzeit-Verfügbarkeit, Lastmanagement. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 1,1 h / 2,2 h / 4,6 h (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Suche im Radar und Auswahl | Fahrer | Echtzeit (h) | – | 2 / 5 / 15 min | A-27 | alle |
| 2 | Reservierung bestätigen (30 Minuten) | System | Echtzeit (h) | 1 | 1 / 1 / 3 min | B-05 | alle |
| 3 | Anreise zur Wallbox | Fahrer | Echtzeit (h) | 2 | 6 / 15 / 30 min | B-05 | alle |
| 3b | Wallbox belegt oder gestört: Meldung | Fahrer | Echtzeit (h) | 3 | 3 / 6 / 15 min | A-27 | Wallbox nicht verfügbar |
| 3c | Alternativvorschlag und neue Reservierung | System | Echtzeit (h) | 3b | 1 / 3 / 6 min | A-27 | Wallbox nicht verfügbar |
| 3d | Zweite Anreise | Fahrer | Echtzeit (h) | 3c | 6 / 15 / 30 min | A-27 | Wallbox nicht verfügbar |
| 4 | Start und Freigabe über das Gadget | System | Echtzeit (h) | 3, 3d | 1 / 2 / 6 min | A-27 | alle |
| 5 | Ladevorgang | Fahrer | Echtzeit (h) | 4 | 0,90 / 1,8 / 3,6 h | A-34 | alle |
| 6 | Ende, Messdaten und Beleg | System | Echtzeit (h) | 5 | 1 / 1 / 3 min | A-27 | alle |
| 7 | Abrechnung auslösen (→ K6) | System | Echtzeit (h) | 6 | 1 / 1 / 3 min | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Suche im Radar und Auswahl<br/><i>Fahrer · 2 / 5 / 15 min</i>"]
    s2["2 Reservierung bestätigen (30 Minuten)<br/><i>System · 1 / 1 / 3 min</i>"]
    s3["3 Anreise zur Wallbox<br/><i>Fahrer · 6 / 15 / 30 min</i>"]
    s3b["3b Wallbox belegt oder gestört: Meldung<br/><i>Fahrer · 3 / 6 / 15 min</i><br/><b>nur: Wallbox nicht verfügbar</b>"]
    s3c["3c Alternativvorschlag und neue Reservierung<br/><i>System · 1 / 3 / 6 min</i><br/><b>nur: Wallbox nicht verfügbar</b>"]
    s3d["3d Zweite Anreise<br/><i>Fahrer · 6 / 15 / 30 min</i><br/><b>nur: Wallbox nicht verfügbar</b>"]
    s4["4 Start und Freigabe über das Gadget<br/><i>System · 1 / 2 / 6 min</i>"]
    s5["5 Ladevorgang<br/><i>Fahrer · 0,90 / 1,8 / 3,6 h</i>"]
    s6["6 Ende, Messdaten und Beleg<br/><i>System · 1 / 1 / 3 min</i>"]
    s7["7 Abrechnung auslösen (→ K6)<br/><i>System · 1 / 1 / 3 min</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s3b
    s3b --> s3c
    s3c --> s3d
    s3 --> s4
    s3d --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    class s1,s2,s3,s3b,s3c,s3d,s4,s5,s6,s7 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K5

**K5 Nichtnutzung und Reservierungsgebühr**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Nicht genutzte Reservierungen korrekt abrechnen und Einsprüche fair klären. |
| Auslöser | Reservierung läuft ohne Start ab. |
| Ergebnis | Gebühr eingezogen oder erlassen, Fahrer und Anbieter informiert. |
| Verantwortlich | R3 Niclas · Entscheidung: R3 |
| Partner und Dritte | Zahlungsdienstleister |
| Schnittstellen zu | K4, K6, K9 |
| Varianten (Wege) | 1) Ohne Einspruch; 2) Mit Einspruch |
| Kennzahlen (Qualität) | Anteil Einsprüche: im Pilot messen; Zeit bis Entscheidung bei Einspruch: Vorschlag ≤ 34 min (realistisch, normal, Variante „Ohne Einspruch“) |
| Risiken und Fehlerfälle | Gebühr rechtlich unzulässig (Z-11 offen); Streit schädigt das Image. |
| Änderung bei Skalierung | Ab Skalierung: automatische Kulanzregeln. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 32 min / 34 min / 45 min (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Reservierung läuft ab (30 Minuten ohne Start) | System | Echtzeit (h) | – | 30 / 30 / 30 min | B-05 | alle |
| 2 | Gebühr berechnen und Beleg erzeugen | System | Echtzeit (h) | 1 | 1 / 1 / 3 min | A-27 | alle |
| 3 | Gebühr einziehen | Zahlungsdienstleister | Echtzeit (h) | 2 | 1 / 3 / 12 min | A-27 | alle |
| 4 | Information an den Fahrer | System | Echtzeit (h) | 2 | 1 / 1 / 6 min | A-27 | alle |
| 5 | Fahrer entscheidet über Einspruch | Fahrer | Frist/Wartezeit (KT) | 4 | 0,0 / 3,0 / 14,0 KT | A-32 | Mit Einspruch |
| 6 | Einspruch prüfen (Datenlage, Anreise) | R3 Niclas | intern (h) | 5 | 0,50 / 1,0 / 2,0 h | A-27 | Mit Einspruch |
| 7 | Entscheidung und Erstattung auslösen | R3 Niclas | intern (h) | 6 | 0,25 / 0,50 / 1,0 h | A-27 | Mit Einspruch |
| 8 | Erstattung beim Zahlungsdienstleister | Zahlungsdienstleister | extern (AT) | 7 | 1,0 / 3,0 / 5,0 AT | A-29 | Mit Einspruch |

```mermaid
flowchart TD
    s1["1 Reservierung läuft ab (30 Minuten ohne Start)<br/><i>System · 30 / 30 / 30 min</i>"]
    s2["2 Gebühr berechnen und Beleg erzeugen<br/><i>System · 1 / 1 / 3 min</i>"]
    s3["3 Gebühr einziehen<br/><i>Zahlungsdienstleister · 1 / 3 / 12 min</i>"]
    s4["4 Information an den Fahrer<br/><i>System · 1 / 1 / 6 min</i>"]
    s5["5 Fahrer entscheidet über Einspruch<br/><i>Fahrer · 0,0 / 3,0 / 14,0 KT</i><br/><b>nur: Mit Einspruch</b>"]
    s6["6 Einspruch prüfen (Datenlage, Anreise)<br/><i>R3 Niclas · 0,50 / 1,0 / 2,0 h</i><br/><b>nur: Mit Einspruch</b>"]
    s7["7 Entscheidung und Erstattung auslösen<br/><i>R3 Niclas · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Mit Einspruch</b>"]
    s8["8 Erstattung beim Zahlungsdienstleister<br/><i>Zahlungsdienstleister · 1,0 / 3,0 / 5,0 AT</i><br/><b>nur: Mit Einspruch</b>"]
    s1 --> s2
    s2 --> s3
    s2 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    class s1,s2,s3,s4 ka
    class s5 kc
    class s6,s7 ki
    class s8 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s2,s1 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K6

**K6 Abrechnung, Zahlung und Auszahlung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Jeden Ladevorgang korrekt abrechnen, einziehen, die Provision einbehalten und den Anbieter termingerecht auszahlen. |
| Auslöser | Abgeschlossener Ladevorgang (K4). |
| Ergebnis | Beleg für Fahrer, Gutschrift und Auszahlung an den Anbieter, Buchungsdaten für U5. |
| Verantwortlich | R5 Tim · Entscheidung: R5 |
| Partner und Dritte | Zahlungsdienstleister (Beispiel Stripe, Mollie) |
| Schnittstellen zu | K4, K9, M2, U5 |
| Varianten (Wege) | 1) Karte; 2) SEPA-Lastschrift; 3) Erste Auszahlung eines neuen Anbieters |
| Kennzahlen (Qualität) | Auszahlung am vereinbarten Termin: 100 %; Abrechnungsfehler je 1.000 Vorgänge: Zielwert festlegen; Zeit von Ladeende bis Gutschrift: Vorschlag ≤ 22 Tage (realistisch, normal, Variante „Karte“) |
| Risiken und Fehlerfälle | Rückbuchungen (Lastschrift bis 8 Wochen, Q-08); Auszahlungsverzug; falsche Eichung der Messdaten. |
| Änderung bei Skalierung | Ab Skalierung: tägliche oder wöchentliche Auszahlung, Rolling Reserve prüfen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 5,8 Tage / 22 Tage / 42 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Messdaten des Ladevorgangs übernehmen | System | Echtzeit (h) | – | 1 / 1 / 6 min | A-27 | alle |
| 2 | Betrag und Provision berechnen, Beleg erstellen | System | Echtzeit (h) | 1 | 1 / 1 / 6 min | A-27 | alle |
| 3 | Zahlung einziehen (Karte) | Zahlungsdienstleister | Echtzeit (h) | 2 | 1 / 1 / 6 min | A-27 | Erste Auszahlung eines neuen Anbieters, Karte |
| 3b | Lastschrift einziehen (Vorankündigung bis zu 14 Tage, kürzer vereinbar) | Zahlungsdienstleister | Frist/Wartezeit (KT) | 2 | 0,0 / 1,0 / 14,0 KT | Q-08 | SEPA-Lastschrift |
| 4 | Abwicklung beim Zahlungsdienstleister (Settlement) | Zahlungsdienstleister | extern (AT) | 3, 3b | 3,0 / 3,0 / 3,0 AT | Q-01 | Karte, SEPA-Lastschrift |
| 4b | Erste Auszahlung frühestens (7 bis 14 Kalendertage nach der ersten Zahlung) | Zahlungsdienstleister | Frist/Wartezeit (KT) | 3 | 7,0 / 10,5 / 14,0 KT | Q-01 | Erste Auszahlung eines neuen Anbieters |
| 5 | Guthaben beim Anbieter verbuchen (Provision abziehen) | System | Echtzeit (h) | 4, 4b | 1 / 3 / 6 min | A-27 | alle |
| 6 | Warten bis zum Auszahlungstermin (Annahme: monatlich) | System | Frist/Wartezeit (KT) | 5 | 0,0 / 15,0 / 31,0 KT | A-33 | alle |
| 7 | Auszahlungslauf prüfen und freigeben (Vier-Augen-Prinzip) | R5 Tim | intern (h) | 6 | 0,25 / 0,50 / 1,0 h | A-27 | alle |
| 8 | Überweisung auf das Bankkonto des Anbieters | Zahlungsdienstleister | extern (AT) | 7 | 1,0 / 2,0 / 4,0 AT | Q-01 | alle |
| 9 | Auszahlungsbeleg an den Anbieter | System | Echtzeit (h) | 8 | 1 / 3 / 12 min | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Messdaten des Ladevorgangs übernehmen<br/><i>System · 1 / 1 / 6 min</i>"]
    s2["2 Betrag und Provision berechnen, Beleg erstellen<br/><i>System · 1 / 1 / 6 min</i>"]
    s3["3 Zahlung einziehen (Karte)<br/><i>Zahlungsdienstleister · 1 / 1 / 6 min</i><br/><b>nur: Erste Auszahlung eines neuen Anbieters, Karte</b>"]
    s3b["3b Lastschrift einziehen<br/>(Vorankündigung bis zu 14 Tage,<br/>kürzer vereinbar)<br/><i>Zahlungsdienstleister · 0,0 / 1,0 / 14,0 KT</i><br/><b>nur: SEPA-Lastschrift</b>"]
    s4["4 Abwicklung beim Zahlungsdienstleister (Settlement)<br/><i>Zahlungsdienstleister · 3,0 / 3,0 / 3,0 AT</i><br/><b>nur: Karte, SEPA-Lastschrift</b>"]
    s4b["4b Erste Auszahlung frühestens (7<br/>bis 14 Kalendertage nach der ersten<br/>Zahlung)<br/><i>Zahlungsdienstleister · 7,0 / 10,5 / 14,0 KT</i><br/><b>nur: Erste Auszahlung eines neuen Anbieters</b>"]
    s5["5 Guthaben beim Anbieter verbuchen (Provision abziehen)<br/><i>System · 1 / 3 / 6 min</i>"]
    s6["6 Warten bis zum Auszahlungstermin (Annahme: monatlich)<br/><i>System · 0,0 / 15,0 / 31,0 KT</i>"]
    s7["7 Auszahlungslauf prüfen und freigeben (Vier-Augen-Prinzip)<br/><i>R5 Tim · 0,25 / 0,50 / 1,0 h</i>"]
    s8["8 Überweisung auf das Bankkonto des Anbieters<br/><i>Zahlungsdienstleister · 1,0 / 2,0 / 4,0 AT</i>"]
    s9["9 Auszahlungsbeleg an den Anbieter<br/><i>System · 1 / 3 / 12 min</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s3b
    s3 --> s4
    s3b --> s4
    s3 --> s4b
    s4 --> s5
    s4b --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    s8 --> s9
    class s1,s2,s3,s5,s9 ka
    class s3b,s4b,s6 kc
    class s4,s8 ke
    class s7 ki
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s8,s9,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K7

**K7 Support und Störungsmanagement**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Anfragen und Störungen von Anbietern und Fahrern schnell und nachvollziehbar lösen. |
| Auslöser | Nutzermeldung per App oder E-Mail. |
| Ergebnis | Gelöstes Ticket, Rückmeldung an den Nutzer, Eintrag für die Auswertung (M3). |
| Verantwortlich | R3 Niclas · Entscheidung: R3 |
| Partner und Dritte | Fulfillment, Hersteller (bei Gadget-Defekt) |
| Schnittstellen zu | K2, K8, K10, K11, M3 |
| Varianten (Wege) | 1) Standardanfrage; 2) Technische Störung; 3) Notfall (Sicherheit, Wallbox blockiert) |
| Kennzahlen (Qualität) | Zeit bis zur Erstantwort: Vorschlag ≤ 2,7 Tage (realistisch, normal, Variante „Standardanfrage“); Lösungszeit: Vorschlag ≤ 2,7 Tage (realistisch, normal, Variante „Standardanfrage“); Zufriedenheit (Bewertung nach Ticket): im Pilot messen |
| Risiken und Fehlerfälle | Teamverfügbarkeit (A-05) reicht für schnelle Reaktion nicht; Notfall ohne Bereitschaft; Wissen nur bei einer Person. |
| Änderung bei Skalierung | Ab Skalierung: Support extern oder eigene Stellen, Chat, Notfallnummer. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 16 h / 2,7 Tage / 8,1 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Meldung geht ein (App oder E-Mail) | Nutzer | Echtzeit (h) | – | 1 / 3 / 6 min | A-27 | alle |
| 2 | Automatische Eingangsbestätigung und Ticket | System | Echtzeit (h) | 1 | 1 / 1 / 3 min | A-27 | alle |
| 3 | Erstantwort und Einstufung | R3 Niclas | intern (h) | 2 | 0,15 / 0,25 / 0,50 h | A-27 | Standardanfrage, Technische Störung |
| 3n | Erstantwort im Bereitschaftsdienst (Notfall) | R3 Niclas | Echtzeit (h) | 2 | 0,25 / 1,0 / 4,0 h | A-28 | Notfall |
| 4s | Antwort recherchieren (FAQ, Konto, Abrechnung) | R3 Niclas | intern (h) | 3 | 0,10 / 0,25 / 0,50 h | A-27 | Standardanfrage |
| 4t | Ferndiagnose (Logs, Firmware, Verbindung) | R1 Damian | intern (h) | 3 | 0,50 / 1,5 / 4,0 h | A-27 | Technische Störung |
| 4n | Sofortmaßnahme (Gadget aus der Ferne sperren, Beteiligte informieren) | R1 Damian | Echtzeit (h) | 3n | 0,10 / 0,25 / 1,0 h | A-28 | Notfall |
| 5 | Lösung umsetzen (Hinweis, Update, Austausch anstoßen) | R1/R2 | intern (h) | 4s, 4t, 4n | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 6 | Rückmeldung an den Nutzer | R3 Niclas | intern (h) | 5 | 0,10 / 0,15 / 0,25 h | A-27 | alle |
| 6b | Nutzer bestätigt oder reagiert | Nutzer | Frist/Wartezeit (KT) | 6 | 0,0 / 1,0 / 3,0 KT | A-32 | alle |
| 7 | Auswertung für M3 (Ursache, Häufigkeit) | R3 Niclas | intern (h) | 6b | 0,10 / 0,20 / 0,40 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Meldung geht ein (App oder E-Mail)<br/><i>Nutzer · 1 / 3 / 6 min</i>"]
    s2["2 Automatische Eingangsbestätigung und Ticket<br/><i>System · 1 / 1 / 3 min</i>"]
    s3["3 Erstantwort und Einstufung<br/><i>R3 Niclas · 0,15 / 0,25 / 0,50 h</i><br/><b>nur: Standardanfrage, Technische Störung</b>"]
    s3n["3n Erstantwort im Bereitschaftsdienst (Notfall)<br/><i>R3 Niclas · 0,25 / 1,0 / 4,0 h</i><br/><b>nur: Notfall</b>"]
    s4s["4s Antwort recherchieren (FAQ, Konto, Abrechnung)<br/><i>R3 Niclas · 0,10 / 0,25 / 0,50 h</i><br/><b>nur: Standardanfrage</b>"]
    s4t["4t Ferndiagnose (Logs, Firmware, Verbindung)<br/><i>R1 Damian · 0,50 / 1,5 / 4,0 h</i><br/><b>nur: Technische Störung</b>"]
    s4n["4n Sofortmaßnahme (Gadget aus der<br/>Ferne sperren, Beteiligte<br/>informieren)<br/><i>R1 Damian · 0,10 / 0,25 / 1,0 h</i><br/><b>nur: Notfall</b>"]
    s5["5 Lösung umsetzen (Hinweis, Update, Austausch anstoßen)<br/><i>R1/R2 · 0,50 / 1,0 / 2,0 h</i>"]
    s6["6 Rückmeldung an den Nutzer<br/><i>R3 Niclas · 0,10 / 0,15 / 0,25 h</i>"]
    s6b["6b Nutzer bestätigt oder reagiert<br/><i>Nutzer · 0,0 / 1,0 / 3,0 KT</i>"]
    s7["7 Auswertung für M3 (Ursache, Häufigkeit)<br/><i>R3 Niclas · 0,10 / 0,20 / 0,40 h</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s3n
    s3 --> s4s
    s3 --> s4t
    s3n --> s4n
    s4s --> s5
    s4t --> s5
    s4n --> s5
    s5 --> s6
    s6 --> s6b
    s6b --> s7
    class s1,s2,s3n,s4n ka
    class s3,s4s,s4t,s5,s6,s7 ki
    class s6b kc
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s4s,s5,s6b,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K8

**K8 Schaden und Versicherung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Schäden an Wallbox, Fahrzeug oder Grundstück schnell sichern, bewerten und über Kulanz oder Versicherung regulieren. |
| Auslöser | Schadenmeldung. |
| Ergebnis | Regulierter Schaden, zufriedene Beteiligte, Ursachenanalyse. |
| Verantwortlich | R6 Ben · Entscheidung: R6 |
| Partner und Dritte | Partnerversicherer |
| Schnittstellen zu | K7, K9, M3, M6 |
| Varianten (Wege) | 1) Bagatellschaden (Kulanz); 2) Versicherungsfall |
| Kennzahlen (Qualität) | Zeit von Meldung bis Regulierung: Vorschlag ≤ 10,3 Tage (realistisch, normal, Variante „Bagatellschaden“); Schadenquote je 1.000 Ladevorgänge: im Pilot messen |
| Risiken und Fehlerfälle | Haftung unklar; Police deckt nicht; Beweise fehlen; Streit Anbieter/Fahrer. |
| Änderung bei Skalierung | Ab Skalierung: Rahmenvertrag mit Versicherer, digitale Schadenmeldung. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 3,7 Tage / 10,3 Tage / 25 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Schadenmeldung mit Fotos und Zeitpunkt | Melder | Echtzeit (h) | – | 0,10 / 0,50 / 2,0 h | A-27 | alle |
| 2 | Eingang und Sofortmaßnahmen (Wallbox sperren, Beteiligte informieren) | R3 Niclas | intern (h) | 1 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 3 | Beweissicherung (Ladedaten, Reservierung, Fotos) | R1 Damian | intern (h) | 2 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 4 | Haftungseinschätzung und Einstufung | R6 Ben | intern (h) | 3 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 5 | Kulanzregulierung entscheiden | R6 Ben | intern (h) | 4 | 0,50 / 1,0 / 2,0 h | A-27 | Bagatellschaden |
| 5b | Auszahlung über den Zahlungsdienstleister | Zahlungsdienstleister | extern (AT) | 5 | 1,0 / 3,0 / 5,0 AT | A-29 | Bagatellschaden |
| 6 | Schadenmeldung an den Versicherer (Formular, Anlagen) | R6 Ben | intern (h) | 4 | 1,0 / 2,0 / 3,0 h | A-27 | Versicherungsfall |
| 7 | Prüfung durch den Versicherer (Obergrenze: ein Monat, danach Abschlagsanspruch) | Versicherer | extern (AT) | 6 | 5,0 / 12,0 / 22,0 AT | Q-09+A-29 | Versicherungsfall |
| 8 | Regulierung und Zahlung | Versicherer | extern (AT) | 7 | 3,0 / 7,0 / 14,0 AT | A-29 | Versicherungsfall |
| 9 | Information und Abschluss | R3 Niclas | intern (h) | 5b, 8 | 0,25 / 0,50 / 1,0 h | A-27 | alle |
| 10 | Ursachenanalyse und Maßnahmen (→ M3) | R6 Ben | intern (h) | 9 | 1,0 / 2,0 / 4,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Schadenmeldung mit Fotos und Zeitpunkt<br/><i>Melder · 0,10 / 0,50 / 2,0 h</i>"]
    s2["2 Eingang und Sofortmaßnahmen<br/>(Wallbox sperren, Beteiligte<br/>informieren)<br/><i>R3 Niclas · 0,50 / 1,0 / 2,0 h</i>"]
    s3["3 Beweissicherung (Ladedaten, Reservierung, Fotos)<br/><i>R1 Damian · 0,50 / 1,0 / 2,0 h</i>"]
    s4["4 Haftungseinschätzung und Einstufung<br/><i>R6 Ben · 0,50 / 1,0 / 2,0 h</i>"]
    s5["5 Kulanzregulierung entscheiden<br/><i>R6 Ben · 0,50 / 1,0 / 2,0 h</i><br/><b>nur: Bagatellschaden</b>"]
    s5b["5b Auszahlung über den Zahlungsdienstleister<br/><i>Zahlungsdienstleister · 1,0 / 3,0 / 5,0 AT</i><br/><b>nur: Bagatellschaden</b>"]
    s6["6 Schadenmeldung an den Versicherer (Formular, Anlagen)<br/><i>R6 Ben · 1,0 / 2,0 / 3,0 h</i><br/><b>nur: Versicherungsfall</b>"]
    s7["7 Prüfung durch den Versicherer<br/>(Obergrenze: ein Monat, danach<br/>Abschlagsanspruch)<br/><i>Versicherer · 5,0 / 12,0 / 22,0 AT</i><br/><b>nur: Versicherungsfall</b>"]
    s8["8 Regulierung und Zahlung<br/><i>Versicherer · 3,0 / 7,0 / 14,0 AT</i><br/><b>nur: Versicherungsfall</b>"]
    s9["9 Information und Abschluss<br/><i>R3 Niclas · 0,25 / 0,50 / 1,0 h</i>"]
    s10["10 Ursachenanalyse und Maßnahmen (→ M3)<br/><i>R6 Ben · 1,0 / 2,0 / 4,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s5b
    s4 --> s6
    s6 --> s7
    s7 --> s8
    s5b --> s9
    s8 --> s9
    s9 --> s10
    class s1 ka
    class s2,s3,s4,s5,s6,s9,s10 ki
    class s5b,s7,s8 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s5b,s1,s2,s5,s9,s4,s10 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K9

**K9 Reklamation, Streitfall und Rückbuchung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Streit zwischen Fahrer und Anbieter sowie Rück- und Chargebacks nachvollziehbar entscheiden. |
| Auslöser | Beschwerde, Rücklastschrift oder Kartenrückbuchung. |
| Ergebnis | Entscheidung, Ausgleich, Dokumentation. |
| Verantwortlich | R3 Niclas · Entscheidung: R3 (Streit), R5 (Zahlung) |
| Partner und Dritte | Zahlungsdienstleister |
| Schnittstellen zu | K4, K5, K6, K7 |
| Varianten (Wege) | 1) Streit Fahrer/Anbieter; 2) Rücklastschrift (SEPA); 3) Kartenrückbuchung |
| Kennzahlen (Qualität) | Zeit bis Entscheidung: Vorschlag ≤ 9,5 Tage (realistisch, normal, Variante „Streit Fahrer/Anbieter“); Anteil Rückbuchungen am Umsatz: im Pilot messen |
| Risiken und Fehlerfälle | Beweise fehlen; Eichrecht-Messdaten angreifbar; Frist verpasst. |
| Änderung bei Skalierung | Ab Skalierung: automatische Regeln, Schlichtungsstelle prüfen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 3,3 Tage / 9,5 Tage / 21 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Meldung oder Benachrichtigung | Beteiligter | Echtzeit (h) | – | 3 / 6 / 30 min | A-27 | alle |
| 2 | Beweissicherung (Messdaten, Chat, Beleg) | R1 Damian | intern (h) | 1 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 3 | Stellungnahme der Gegenseite einholen | Gegenseite | Frist/Wartezeit (KT) | 2 | 1,0 / 3,0 / 7,0 KT | A-32 | Streit Fahrer/Anbieter |
| 4 | Prüfung und Entscheidung | R3 Niclas | intern (h) | 3 | 0,50 / 1,0 / 2,0 h | A-27 | Streit Fahrer/Anbieter |
| 5 | Ausgleich, Erstattung oder Provisionsanpassung | Zahlungsdienstleister | extern (AT) | 4 | 1,0 / 3,0 / 5,0 AT | A-29 | Streit Fahrer/Anbieter |
| 3b | Frist prüfen (autorisiert 8 Wochen, nicht autorisiert 13 Monate) | R5 Tim | intern (h) | 2 | 0,25 / 0,50 / 1,0 h | Q-08 | Rücklastschrift |
| 4b | Mandat und Beleg nachweisen, Forderung geltend machen | R5 Tim | intern (h) | 3b | 1,0 / 2,0 / 4,0 h | A-27 | Rücklastschrift |
| 5b | Erneuter Einzug, Mahnung oder Abschreibung | Zahlungsdienstleister | extern (AT) | 4b | 3,0 / 6,0 / 10,0 AT | A-29 | Rücklastschrift |
| 3c | Nachweise beim Kartenanbieter einreichen (Frist des Kartenanbieters, nicht belegt) | R5 Tim | intern (h) | 2 | 1,0 / 2,0 / 3,0 h | A-27 | Kartenrückbuchung |
| 4c | Entscheidung des Kartenanbieters | Zahlungsdienstleister | extern (AT) | 3c | 10,0 / 20,0 / 40,0 AT | A-29 | Kartenrückbuchung |
| 6 | Rückmeldung an die Beteiligten und Ablage | R3 Niclas | intern (h) | 5, 5b, 4c | 0,25 / 0,50 / 1,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Meldung oder Benachrichtigung<br/><i>Beteiligter · 3 / 6 / 30 min</i>"]
    s2["2 Beweissicherung (Messdaten, Chat, Beleg)<br/><i>R1 Damian · 0,50 / 1,0 / 2,0 h</i>"]
    s3["3 Stellungnahme der Gegenseite einholen<br/><i>Gegenseite · 1,0 / 3,0 / 7,0 KT</i><br/><b>nur: Streit Fahrer/Anbieter</b>"]
    s4["4 Prüfung und Entscheidung<br/><i>R3 Niclas · 0,50 / 1,0 / 2,0 h</i><br/><b>nur: Streit Fahrer/Anbieter</b>"]
    s5["5 Ausgleich, Erstattung oder Provisionsanpassung<br/><i>Zahlungsdienstleister · 1,0 / 3,0 / 5,0 AT</i><br/><b>nur: Streit Fahrer/Anbieter</b>"]
    s3b["3b Frist prüfen (autorisiert 8 Wochen, nicht autorisiert 13 Monate)<br/><i>R5 Tim · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Rücklastschrift</b>"]
    s4b["4b Mandat und Beleg nachweisen, Forderung geltend machen<br/><i>R5 Tim · 1,0 / 2,0 / 4,0 h</i><br/><b>nur: Rücklastschrift</b>"]
    s5b["5b Erneuter Einzug, Mahnung oder Abschreibung<br/><i>Zahlungsdienstleister · 3,0 / 6,0 / 10,0 AT</i><br/><b>nur: Rücklastschrift</b>"]
    s3c["3c Nachweise beim Kartenanbieter<br/>einreichen (Frist des<br/>Kartenanbieters, nicht belegt)<br/><i>R5 Tim · 1,0 / 2,0 / 3,0 h</i><br/><b>nur: Kartenrückbuchung</b>"]
    s4c["4c Entscheidung des Kartenanbieters<br/><i>Zahlungsdienstleister · 10,0 / 20,0 / 40,0 AT</i><br/><b>nur: Kartenrückbuchung</b>"]
    s6["6 Rückmeldung an die Beteiligten und Ablage<br/><i>R3 Niclas · 0,25 / 0,50 / 1,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s2 --> s3b
    s3b --> s4b
    s4b --> s5b
    s2 --> s3c
    s3c --> s4c
    s5 --> s6
    s5b --> s6
    s4c --> s6
    class s1 ka
    class s2,s4,s3b,s4b,s3c,s6 ki
    class s3 kc
    class s5,s5b,s4c ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K10

**K10 Gadget-Rückgabe und Pfanderstattung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Ein Gadget zurückholen, prüfen und das Pfand korrekt erstatten. |
| Auslöser | Rückgabewunsch des Anbieters (Kündigung der Teilnahme). |
| Ergebnis | Gadget geprüft und wieder verwendbar oder ausgemustert, Pfand erstattet oder verrechnet. |
| Verantwortlich | R2 Jannik · Entscheidung: R2 |
| Partner und Dritte | Paketdienst, Fulfillment, Zahlungsdienstleister |
| Schnittstellen zu | K2, K11, K6 |
| Varianten (Wege) | 1) Rückgabe ohne Mangel; 2) Rückgabe mit Defekt oder Schaden |
| Kennzahlen (Qualität) | Zeit von Rückgabewunsch bis Pfandgutschrift: Vorschlag ≤ 21 Tage (realistisch, normal, Variante „Rückgabe ohne Mangel“); Rückgabequote: im Pilot messen; Anteil defekter Rückgaben: im Pilot messen |
| Risiken und Fehlerfälle | Gadget kommt nicht zurück; Streit um Schäden; Pfand rechtlich ungeklärt (N-3). |
| Änderung bei Skalierung | Ab Skalierung: Abholung per Installateur, Pfand digital. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 8,9 Tage / 21 Tage / 48 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Rückgabewunsch in der App | Anbieter | Echtzeit (h) | – | 3 / 6 / 18 min | A-27 | alle |
| 2 | Retourenlabel und Anleitung erzeugen | System | Echtzeit (h) | 1 | 1 / 1 / 6 min | A-27 | alle |
| 3 | Anbieter verpackt und gibt das Paket ab | Anbieter | Frist/Wartezeit (KT) | 2 | 1,0 / 5,0 / 14,0 KT | A-32 | alle |
| 4 | Transport zum Fulfillment | Paketdienst | extern (AT) | 3 | 2,0 / 3,0 / 5,0 AT | A-30 | alle |
| 5 | Wareneingang und Sichtprüfung | Fulfillment | extern (AT) | 4 | 1,0 / 2,0 / 5,0 AT | A-29 | alle |
| 6 | Funktions- und Siegelprüfung | Fulfillment | extern (AT) | 5 | 0,5 / 1,0 / 3,0 AT | A-29 | alle |
| 7 | Befund und Pfandentscheidung | R2 Jannik | intern (h) | 6 | 0,25 / 0,50 / 1,0 h | A-27 | Rückgabe ohne Mangel |
| 7b | Schadensbewertung, Kommunikation und Verrechnung | R2 Jannik | intern (h) | 6 | 0,50 / 1,5 / 3,0 h | A-27 | Rückgabe mit Defekt oder Schaden |
| 7c | Anbieter nimmt Stellung oder widerspricht | Anbieter | Frist/Wartezeit (KT) | 7b | 0,0 / 3,0 / 14,0 KT | A-32 | Rückgabe mit Defekt oder Schaden |
| 7d | Klärung und endgültige Entscheidung | R2 Jannik | intern (h) | 7c | 0,50 / 1,0 / 2,0 h | A-27 | Rückgabe mit Defekt oder Schaden |
| 8 | Erstattung auslösen | System | Echtzeit (h) | 7, 7d | 6 / 12 / 30 min | A-27 | alle |
| 9 | Gutschrift beim Zahlungsdienstleister | Zahlungsdienstleister | extern (AT) | 8 | 2,0 / 5,0 / 10,0 AT | A-29 | alle |
| 10 | Aufbereitung und Wiedereinlagerung oder Ausmusterung | Fulfillment | extern (AT) | 6 | 1,0 / 3,0 / 7,0 AT | A-29 | alle |

```mermaid
flowchart TD
    s1["1 Rückgabewunsch in der App<br/><i>Anbieter · 3 / 6 / 18 min</i>"]
    s2["2 Retourenlabel und Anleitung erzeugen<br/><i>System · 1 / 1 / 6 min</i>"]
    s3["3 Anbieter verpackt und gibt das Paket ab<br/><i>Anbieter · 1,0 / 5,0 / 14,0 KT</i>"]
    s4["4 Transport zum Fulfillment<br/><i>Paketdienst · 2,0 / 3,0 / 5,0 AT</i>"]
    s5["5 Wareneingang und Sichtprüfung<br/><i>Fulfillment · 1,0 / 2,0 / 5,0 AT</i>"]
    s6["6 Funktions- und Siegelprüfung<br/><i>Fulfillment · 0,5 / 1,0 / 3,0 AT</i>"]
    s7["7 Befund und Pfandentscheidung<br/><i>R2 Jannik · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Rückgabe ohne Mangel</b>"]
    s7b["7b Schadensbewertung, Kommunikation und Verrechnung<br/><i>R2 Jannik · 0,50 / 1,5 / 3,0 h</i><br/><b>nur: Rückgabe mit Defekt oder Schaden</b>"]
    s7c["7c Anbieter nimmt Stellung oder widerspricht<br/><i>Anbieter · 0,0 / 3,0 / 14,0 KT</i><br/><b>nur: Rückgabe mit Defekt oder Schaden</b>"]
    s7d["7d Klärung und endgültige Entscheidung<br/><i>R2 Jannik · 0,50 / 1,0 / 2,0 h</i><br/><b>nur: Rückgabe mit Defekt oder Schaden</b>"]
    s8["8 Erstattung auslösen<br/><i>System · 6 / 12 / 30 min</i>"]
    s9["9 Gutschrift beim Zahlungsdienstleister<br/><i>Zahlungsdienstleister · 2,0 / 5,0 / 10,0 AT</i>"]
    s10["10 Aufbereitung und Wiedereinlagerung oder Ausmusterung<br/><i>Fulfillment · 1,0 / 3,0 / 7,0 AT</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s6 --> s7b
    s7b --> s7c
    s7c --> s7d
    s7 --> s8
    s7d --> s8
    s8 --> s9
    s6 --> s10
    class s1,s2,s8 ka
    class s3,s7c kc
    class s4,s5,s6,s9,s10 ke
    class s7,s7b,s7d ki
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s8,s9,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K11

**K11 Gadget-Austausch bei Defekt (Garantie G-1)**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Ein defektes Gadget schnell ersetzen, ohne Kosten für den Anbieter, und den Fall mit dem Fertiger klären. |
| Auslöser | Störungsmeldung mit Verdacht auf Hardwaredefekt (aus K7). |
| Ergebnis | Funktionierendes Ersatzgerät, Fehlerursache dokumentiert, Garantiefall mit dem Fertiger geklärt. |
| Verantwortlich | R2 Jannik · Entscheidung: R2 |
| Partner und Dritte | Fulfillment, Paketdienst, Fertiger |
| Schnittstellen zu | K7, K10, K15, M3 |
| Varianten (Wege) | 1) Fernlösung (Firmware); 2) Vorab-Austausch; 3) Austausch nach Rücksendung |
| Kennzahlen (Qualität) | Zeit ohne funktionierendes Gadget: Vorschlag ≤ 3,0 Tage (realistisch, normal, Variante „Fernlösung“); Defektquote: im Pilot messen |
| Risiken und Fehlerfälle | Fertiger lehnt Garantie ab; Ersatzgeräte fehlen; Fehler tritt serienweise auf. |
| Änderung bei Skalierung | Ab Skalierung: Ersatzteilpool, Vor-Ort-Service über Partner. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 23 h / 3,0 Tage / 11,9 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Störungsmeldung (aus K7) | Anbieter | Echtzeit (h) | – | 3 / 6 / 18 min | A-27 | alle |
| 2 | Ferndiagnose und Log-Analyse | R1 Damian | intern (h) | 1 | 0,50 / 1,5 / 4,0 h | A-27 | alle |
| 3 | Entscheidung: Austausch nötig? | R2 Jannik | intern (h) | 2 | 0,10 / 0,25 / 0,50 h | A-27 | alle |
| 3f | Firmware-Korrektur erstellen und ausrollen | R1 Damian | intern (h) | 3 | 0,50 / 1,0 / 3,0 h | A-27 | Fernlösung |
| 4 | Ersatzgerät kommissionieren (Vorab) | Fulfillment | extern (AT) | 3 | 1,0 / 1,0 / 2,0 AT | A-29 | Vorab-Austausch |
| 4b | Versand des Ersatzgeräts | Paketdienst | extern (AT) | 4 | 1,0 / 2,0 / 3,0 AT | A-30 | Vorab-Austausch |
| 5r | Altgerät zurücksenden (Anbieter ohne Gerät) | Anbieter | Frist/Wartezeit (KT) | 3 | 1,0 / 5,0 / 14,0 KT | A-32 | Austausch nach Rücksendung |
| 5s | Transport und Prüfung beim Fulfillment | Fulfillment | extern (AT) | 5r | 3,0 / 5,0 / 8,0 AT | A-30 | Austausch nach Rücksendung |
| 5t | Ersatzgerät versenden | Fulfillment | extern (AT) | 5s | 2,0 / 3,0 / 5,0 AT | A-30 | Austausch nach Rücksendung |
| 6 | Anbieter tauscht das Gerät und richtet es ein | Anbieter | Frist/Wartezeit (KT) | 4b, 5t | 1,0 / 3,0 / 10,0 KT | A-32 | Austausch nach Rücksendung, Vorab-Austausch |
| 7 | Altgerät zurücksenden (nach dem Austausch) | Anbieter | Frist/Wartezeit (KT) | 6 | 3,0 / 5,0 / 10,0 KT | A-32 | Vorab-Austausch |
| 8 | Fehlerursache, Garantiefall mit dem Fertiger (Gewährleistung, Q-11: zwei Jahre ab Ablieferung) | Fertiger | extern (AT) | 7, 5s | 5,0 / 15,0 / 30,0 AT | A-29 | Austausch nach Rücksendung, Vorab-Austausch |
| 9 | Dokumentation für M3 | R2 Jannik | intern (h) | 3f, 6, 8 | 0,25 / 0,50 / 1,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Störungsmeldung (aus K7)<br/><i>Anbieter · 3 / 6 / 18 min</i>"]
    s2["2 Ferndiagnose und Log-Analyse<br/><i>R1 Damian · 0,50 / 1,5 / 4,0 h</i>"]
    s3["3 Entscheidung: Austausch nötig?<br/><i>R2 Jannik · 0,10 / 0,25 / 0,50 h</i>"]
    s3f["3f Firmware-Korrektur erstellen und ausrollen<br/><i>R1 Damian · 0,50 / 1,0 / 3,0 h</i><br/><b>nur: Fernlösung</b>"]
    s4["4 Ersatzgerät kommissionieren (Vorab)<br/><i>Fulfillment · 1,0 / 1,0 / 2,0 AT</i><br/><b>nur: Vorab-Austausch</b>"]
    s4b["4b Versand des Ersatzgeräts<br/><i>Paketdienst · 1,0 / 2,0 / 3,0 AT</i><br/><b>nur: Vorab-Austausch</b>"]
    s5r["5r Altgerät zurücksenden (Anbieter ohne Gerät)<br/><i>Anbieter · 1,0 / 5,0 / 14,0 KT</i><br/><b>nur: Austausch nach Rücksendung</b>"]
    s5s["5s Transport und Prüfung beim Fulfillment<br/><i>Fulfillment · 3,0 / 5,0 / 8,0 AT</i><br/><b>nur: Austausch nach Rücksendung</b>"]
    s5t["5t Ersatzgerät versenden<br/><i>Fulfillment · 2,0 / 3,0 / 5,0 AT</i><br/><b>nur: Austausch nach Rücksendung</b>"]
    s6["6 Anbieter tauscht das Gerät und richtet es ein<br/><i>Anbieter · 1,0 / 3,0 / 10,0 KT</i><br/><b>nur: Austausch nach Rücksendung, Vorab-Austausch</b>"]
    s7["7 Altgerät zurücksenden (nach dem Austausch)<br/><i>Anbieter · 3,0 / 5,0 / 10,0 KT</i><br/><b>nur: Vorab-Austausch</b>"]
    s8["8 Fehlerursache, Garantiefall mit<br/>dem Fertiger (Gewährleistung, Q-11:<br/>zwei Jahre ab Ablieferung)<br/><i>Fertiger · 5,0 / 15,0 / 30,0 AT</i><br/><b>nur: Austausch nach Rücksendung, Vorab-Austausch</b>"]
    s9["9 Dokumentation für M3<br/><i>R2 Jannik · 0,25 / 0,50 / 1,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s3f
    s3 --> s4
    s4 --> s4b
    s3 --> s5r
    s5r --> s5s
    s5s --> s5t
    s4b --> s6
    s5t --> s6
    s6 --> s7
    s7 --> s8
    s5s --> s8
    s3f --> s9
    s6 --> s9
    s8 --> s9
    class s1 ka
    class s2,s3,s3f,s9 ki
    class s4,s4b,s5s,s5t,s8 ke
    class s5r,s6,s7 kc
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s2,s3f,s9 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K12

**K12 Kompatibilitätsliste und Hersteller-Profile pflegen**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Aufbau, Pilot, Skalierung |
| Ziel | Wallbox-Modelle prüfen, Hersteller-Profile für das Gadget entwickeln und die Liste kompatibler Modelle aktuell halten. |
| Auslöser | Neue Anbieteranfrage mit unbekanntem Modell, Marktbeobachtung, Herstelleränderung. |
| Ergebnis | Freigegebenes Profil, aktualisierte Liste, Information an Vertrieb (K1). |
| Verantwortlich | R1 Damian · Entscheidung: R1 (Technik), R2 (Test) |
| Partner und Dritte | Wallbox-Hersteller, Agentur |
| Schnittstellen zu | K1, K2, K13, K14 |
| Varianten (Wege) | 1) Modell mit offener Schnittstelle; 2) Modell mit Herstelleranfrage |
| Kennzahlen (Qualität) | Anteil Anfragen mit kompatiblem Modell: im Pilot messen; Zeit von Anfrage bis Profil: Vorschlag ≤ 30 Tage (realistisch, normal, Variante „Modell mit offener Schnittstelle“) |
| Risiken und Fehlerfälle | Hersteller sperrt oder ändert Schnittstelle; Profil fehlerhaft. |
| Änderung bei Skalierung | Ab Skalierung: Hersteller-Kooperationen, automatische Tests. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 13,1 Tage / 30 Tage / 84 Tage (2,8 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Anlass erfassen (Modell, Quelle) | R1 Damian | intern (h) | – | 0,25 / 0,50 / 1,0 h | A-27 | alle |
| 2 | Dokumentation und Schnittstelle prüfen (OCPP, Modbus, MQTT, HTTP) | R1 Damian | intern (h) | 1 | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 3 | Anfrage beim Hersteller (Freischaltung, Dokumentation) | Hersteller | extern (AT) | 2 | 3,0 / 7,0 / 20,0 AT | A-29 | Modell mit Herstelleranfrage |
| 4 | Labor- oder Pilottest mit geliehenem Gerät | R2 Jannik | intern (h) | 2, 3 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 5 | Profil entwickeln (Firmware und Backend) | Agentur | extern (AT) | 4 | 5,0 / 10,0 / 25,0 AT | A-35 | alle |
| 6 | Test und Freigabe (Regression) | R1 Damian | intern (h) | 5 | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 7 | Aufnahme in die Liste und Information an Vertrieb | R4 Gregor | intern (h) | 6 | 0,50 / 1,0 / 2,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Anlass erfassen (Modell, Quelle)<br/><i>R1 Damian · 0,25 / 0,50 / 1,0 h</i>"]
    s2["2 Dokumentation und Schnittstelle prüfen (OCPP, Modbus, MQTT, HTTP)<br/><i>R1 Damian · 2,0 / 4,0 / 8,0 h</i>"]
    s3["3 Anfrage beim Hersteller (Freischaltung, Dokumentation)<br/><i>Hersteller · 3,0 / 7,0 / 20,0 AT</i><br/><b>nur: Modell mit Herstelleranfrage</b>"]
    s4["4 Labor- oder Pilottest mit geliehenem Gerät<br/><i>R2 Jannik · 4,0 / 8,0 / 16,0 h</i>"]
    s5["5 Profil entwickeln (Firmware und Backend)<br/><i>Agentur · 5,0 / 10,0 / 25,0 AT</i>"]
    s6["6 Test und Freigabe (Regression)<br/><i>R1 Damian · 2,0 / 4,0 / 8,0 h</i>"]
    s7["7 Aufnahme in die Liste und Information an Vertrieb<br/><i>R4 Gregor · 0,50 / 1,0 / 2,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s4
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    class s1,s2,s4,s6,s7 ki
    class s3,s5 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s1,s6,s2,s5,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K13

**K13 App-Entwicklung und Release**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Aufbau, Pilot, Skalierung |
| Ziel | Anforderungen in getestete, freigegebene App-Versionen umsetzen und in den Stores veröffentlichen. |
| Auslöser | Anforderung, Fehlermeldung, Rechtsänderung. |
| Ergebnis | Veröffentlichte App-Version, dokumentierter Stand, Monitoring. |
| Verantwortlich | R1 Damian · Entscheidung: R1, Freigabe R6 |
| Partner und Dritte | Agentur (Entwicklung), Hosting, App-Stores |
| Schnittstellen zu | K12, M5, U3, U8 |
| Varianten (Wege) | 1) Funktion (Sprint); 2) Hotfix; 3) Erstveröffentlichung (MVP) |
| Kennzahlen (Qualität) | Zeit von Anforderung bis Release (Funktion): Vorschlag ≤ 56 Tage (realistisch, normal, Variante „Funktion“); Hotfix bis Release: Vorschlag ≤ 56 Tage (realistisch, normal, Variante „Funktion“); Fehler nach Release: Zielwert festlegen |
| Risiken und Fehlerfälle | Abhängigkeit von der Agentur (Quellcode-Rechte); Store lehnt ab; Fehler in der Abrechnung. |
| Änderung bei Skalierung | Ab Skalierung: eigenes Entwicklerteam (Position 4 und 5 der Kostenstruktur). |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 25 Tage / 56 Tage / 137 Tage (4,5 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Anforderung erfassen und priorisieren | R1 Damian | intern (h) | – | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 2 | Spezifikation und Abnahmekriterien | R1 Damian | intern (h) | 1 | 3,0 / 6,0 / 12,0 h | A-27 | Erstveröffentlichung, Funktion |
| 3 | Beauftragung und Sprintplanung | R1 Damian | intern (h) | 2, 1 | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 4 | Entwicklung | Agentur | extern (AT) | 3 | 10,0 / 20,0 / 40,0 AT | A-35 | alle |
| 5 | Interner Test (Testfälle, Geräte) | R1 Damian | intern (h) | 4 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 6 | Abnahme und Freigabe (Vier-Augen-Prinzip) | R1/R6 | intern (h) | 5 | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 7 | Build und Store-Einreichung | R1 Damian | intern (h) | 6 | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 8a | Prüfung Apple (mindestens 50 % unter 24 h, 90 % unter 48 h) | Apple | Frist/Wartezeit (KT) | 7 | 0,5 / 1,0 / 2,0 KT | Q-03 | alle |
| 8b | Prüfung Google (meist bis zu 7 Tage) | Google | Frist/Wartezeit (KT) | 7 | 0,2 / 2,0 / 7,0 KT | Q-04 | alle |
| 8c | Geschlossener Test, 14 aufeinanderfolgende Tage (laut Seite für persönliche Konten) | Tester | Frist/Wartezeit (KT) | 6 | 14,0 / 14,0 / 14,0 KT | Q-04 | Erstveröffentlichung |
| 9 | Stufenweiser Rollout | System | Frist/Wartezeit (KT) | 8a, 8b, 8c | 1,0 / 2,0 / 3,0 KT | A-27 | alle |
| 10 | Monitoring nach dem Release (Abstürze, Abrechnung) | R1 Damian | intern (h) | 9 | 1,0 / 2,0 / 4,0 h | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Anforderung erfassen und priorisieren<br/><i>R1 Damian · 2,0 / 4,0 / 8,0 h</i>"]
    s2["2 Spezifikation und Abnahmekriterien<br/><i>R1 Damian · 3,0 / 6,0 / 12,0 h</i><br/><b>nur: Erstveröffentlichung, Funktion</b>"]
    s3["3 Beauftragung und Sprintplanung<br/><i>R1 Damian · 1,0 / 2,0 / 4,0 h</i>"]
    s4["4 Entwicklung<br/><i>Agentur · 10,0 / 20,0 / 40,0 AT</i>"]
    s5["5 Interner Test (Testfälle, Geräte)<br/><i>R1 Damian · 4,0 / 8,0 / 16,0 h</i>"]
    s6["6 Abnahme und Freigabe (Vier-Augen-Prinzip)<br/><i>R1/R6 · 1,0 / 2,0 / 3,0 h</i>"]
    s7["7 Build und Store-Einreichung<br/><i>R1 Damian · 1,0 / 2,0 / 4,0 h</i>"]
    s8a["8a Prüfung Apple (mindestens 50 % unter 24 h, 90 % unter 48 h)<br/><i>Apple · 0,5 / 1,0 / 2,0 KT</i>"]
    s8b["8b Prüfung Google (meist bis zu 7 Tage)<br/><i>Google · 0,2 / 2,0 / 7,0 KT</i>"]
    s8c["8c Geschlossener Test, 14<br/>aufeinanderfolgende Tage (laut Seite<br/>für persönliche Konten)<br/><i>Tester · 14,0 / 14,0 / 14,0 KT</i><br/><b>nur: Erstveröffentlichung</b>"]
    s9["9 Stufenweiser Rollout<br/><i>System · 1,0 / 2,0 / 3,0 KT</i>"]
    s10["10 Monitoring nach dem Release (Abstürze, Abrechnung)<br/><i>R1 Damian · 1,0 / 2,0 / 4,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s1 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8a
    s7 --> s8b
    s6 --> s8c
    s8a --> s9
    s8b --> s9
    s8c --> s9
    s9 --> s10
    class s1,s2,s3,s5,s6,s7,s10 ki
    class s4 ke
    class s8a,s8b,s8c,s9 kc
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s8b,s9,s4,s10,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K14

**K14 Gadget-Entwicklung, Zulassung und Erstserie**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Aufbau |
| Ziel | Das Gadget von der Anforderung bis zur zugelassenen Erstserie bringen (Gates Eichrecht und CE). |
| Auslöser | Beschluss Gadget (I.6), Gate N-2. |
| Ergebnis | Zugelassenes, getestetes Gadget in der Erstserie, eingelagert beim Fulfillment. |
| Verantwortlich | R2 Jannik · Entscheidung: Gruppe |
| Partner und Dritte | Eichbehörde, Kanzlei, Entwicklungsdienstleister, Fertiger, Prüfstellen (Eichrecht, CE) |
| Schnittstellen zu | K12, K15, M5, U4 |
| Varianten (Wege) | 1) Option A (Software-Anbindung); 2) Option B (Zähler im Stromkreis) |
| Kennzahlen (Qualität) | Zeit von Konzeptbeschluss bis zugelassener Erstserie: Vorschlag ≤ 457 Tage (15,0 Mon.) (realistisch, normal, Variante „Option A“); Zulassungen vollständig vor dem ersten Versand: 100 % |
| Risiken und Fehlerfälle | Eichrecht oder CE scheitert; Mindestabnahme zu hoch; Fertiger liefert verspätet. |
| Änderung bei Skalierung | Ab Skalierung: zweite Hardware-Generation, Hersteller-Kooperationen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 217 Tage (7,1 Mon.) / 457 Tage (15,0 Mon.) / 981 Tage (32,3 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Anforderungen und Machbarkeit festlegen (T-1 bis T-9) | R2 Jannik | intern (h) | – | 8,0 / 16,0 / 32,0 h | A-27 | alle |
| 2 | Schriftliche Auskunft der Eichbehörde (Gate N-2) | Eichbehörde | extern (AT) | 1 | 10,0 / 30,0 / 60,0 AT | A-31 | alle |
| 3 | Rechtsprüfung Eichrecht und Haftung | Kanzlei | extern (AT) | 1 | 5,0 / 10,0 / 20,0 AT | A-29 | alle |
| 4a | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 2, 3 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 4b | Entscheidung Option A oder B und Gadget-Konzept | Gruppe | Echtzeit (h) | 4a | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 5 | Auswahl Entwicklungs- und Fertigungspartner (→ M5 Hardware) | R2 Jannik | Verweis | 4b | Dauer von M5, Hardware | M5 | alle |
| 6 | Design und Entwicklung (Hardware, Firmware, Messlogik) | Entwicklungsdienstleister | extern (AT) | 5 | 40,0 / 80,0 / 160,0 AT | A-35 | alle |
| 7 | Prototypen fertigen (Teile, Bestückung, Gehäuse) | Fertiger | extern (AT) | 6 | 10,0 / 15,0 / 25,0 AT | S-03+A-35 | alle |
| 8 | Labortest und Fehlerbehebung | Entwicklungsdienstleister | extern (AT) | 7 | 5,0 / 10,0 / 20,0 AT | A-35 | alle |
| 9a | Feldtest im Betrieb (geliehene Wallboxen, Pilot-Anbieter) | Pilot-Anbieter | Frist/Wartezeit (KT) | 8 | 14,0 / 28,0 / 56,0 KT | A-35 | alle |
| 9b | Feldtest auswerten | R2 Jannik | intern (h) | 9a | 16,0 / 32,0 / 48,0 h | A-27 | alle |
| 10 | Eichrechtliche Konformitätsbewertung (Prüfstelle) | Prüfstelle | extern (AT) | 8 | 30,0 / 60,0 / 120,0 AT | A-31 | alle |
| 11 | CE-Prüfung (EMV, Sicherheit, ggf. Funk) | Prüflabor | extern (AT) | 8 | 15,0 / 25,0 / 50,0 AT | A-31 | alle |
| 12 | Freigabe Serienfertigung | Gruppe | Echtzeit (h) | 10, 11, 9b | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 13 | Erstserie fertigen (inklusive Mindestabnahme) | Fertiger | extern (AT) | 12 | 25,0 / 40,0 / 70,0 AT | A-35 | alle |
| 14 | Wareneingangsprüfung (Stichprobe) | R2 Jannik | intern (h) | 13 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 15 | Versand an das Fulfillment und Einlagerung | Fertiger/Fulfillment | extern (AT) | 14 | 2,0 / 4,0 / 8,0 AT | A-30 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Anforderungen und Machbarkeit festlegen (T-1 bis T-9)<br/><i>R2 Jannik · 8,0 / 16,0 / 32,0 h</i>"]
    s2["2 Schriftliche Auskunft der Eichbehörde (Gate N-2)<br/><i>Eichbehörde · 10,0 / 30,0 / 60,0 AT</i>"]
    s3["3 Rechtsprüfung Eichrecht und Haftung<br/><i>Kanzlei · 5,0 / 10,0 / 20,0 AT</i>"]
    s4a["4a Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s4b["4b Entscheidung Option A oder B und Gadget-Konzept<br/><i>Gruppe · 2,0 / 3,0 / 5,0 h</i>"]
    s5["5 Auswahl Entwicklungs- und Fertigungspartner (→ M5 Hardware)<br/><i>R2 Jannik · Verweis</i>"]
    s6["6 Design und Entwicklung (Hardware, Firmware, Messlogik)<br/><i>Entwicklungsdienstleister · 40,0 / 80,0 / 160,0 AT</i>"]
    s7["7 Prototypen fertigen (Teile, Bestückung, Gehäuse)<br/><i>Fertiger · 10,0 / 15,0 / 25,0 AT</i>"]
    s8["8 Labortest und Fehlerbehebung<br/><i>Entwicklungsdienstleister · 5,0 / 10,0 / 20,0 AT</i>"]
    s9a["9a Feldtest im Betrieb (geliehene Wallboxen, Pilot-Anbieter)<br/><i>Pilot-Anbieter · 14,0 / 28,0 / 56,0 KT</i>"]
    s9b["9b Feldtest auswerten<br/><i>R2 Jannik · 16,0 / 32,0 / 48,0 h</i>"]
    s10["10 Eichrechtliche Konformitätsbewertung (Prüfstelle)<br/><i>Prüfstelle · 30,0 / 60,0 / 120,0 AT</i>"]
    s11["11 CE-Prüfung (EMV, Sicherheit, ggf. Funk)<br/><i>Prüflabor · 15,0 / 25,0 / 50,0 AT</i>"]
    s12["12 Freigabe Serienfertigung<br/><i>Gruppe · 2,0 / 3,0 / 5,0 h</i>"]
    s13["13 Erstserie fertigen (inklusive Mindestabnahme)<br/><i>Fertiger · 25,0 / 40,0 / 70,0 AT</i>"]
    s14["14 Wareneingangsprüfung (Stichprobe)<br/><i>R2 Jannik · 4,0 / 8,0 / 16,0 h</i>"]
    s15["15 Versand an das Fulfillment und Einlagerung<br/><i>Fertiger/Fulfillment · 2,0 / 4,0 / 8,0 AT</i>"]
    s1 --> s2
    s1 --> s3
    s2 --> s4a
    s3 --> s4a
    s4a --> s4b
    s4b --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    s8 --> s9a
    s9a --> s9b
    s8 --> s10
    s8 --> s11
    s10 --> s12
    s11 --> s12
    s9b --> s12
    s12 --> s13
    s13 --> s14
    s14 --> s15
    class s1,s9b,s14 ki
    class s2,s3,s6,s7,s8,s10,s11,s13,s15 ke
    class s4a,s9a kc
    class s4b,s12 ka
    class s5 kr
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s14,s1,s6,s4b,s12,s2,s5,s8,s13,s10,s15,s7,s4a crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K15

**K15 Gadget-Nachbestellung und Wareneingang**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Gadgets bedarfsgerecht nachbestellen, bei Eingang prüfen und verfügbar melden. |
| Auslöser | Bestand unter Meldebestand oder Prognose (A-06). |
| Ergebnis | Geprüfte Gadgets beim Fulfillment, Bestand aktualisiert. |
| Verantwortlich | R2 Jannik · Entscheidung: R2 |
| Partner und Dritte | Fertiger, Fulfillment |
| Schnittstellen zu | K2, K11, K14 |
| Varianten (Wege) | 1) Regelnachbestellung; 2) Eilbestellung |
| Kennzahlen (Qualität) | Lieferzeit von Bestellung bis Verfügbarkeit: Vorschlag ≤ 56 Tage (realistisch, normal, Variante „Regelnachbestellung“); Fehlerquote Wareneingang: Zielwert festlegen |
| Risiken und Fehlerfälle | Lieferengpass bei Bauteilen; Qualitätsabweichung der Serie. |
| Änderung bei Skalierung | Ab Skalierung: Rahmenvertrag, Sicherheitsbestand. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 35 Tage / 56 Tage / 99 Tage (3,3 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Bestandsprüfung und Bedarfsplanung | R2 Jannik | intern (h) | – | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 2 | Bestellung beim Fertiger | R2 Jannik | intern (h) | 1 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 3 | Auftragsbestätigung | Fertiger | extern (AT) | 2 | 1,0 / 2,0 / 5,0 AT | A-29 | alle |
| 4 | Fertigung | Fertiger | extern (AT) | 3 | 20,0 / 30,0 / 50,0 AT | A-35 | alle |
| 5 | Versand an das Fulfillment | Fertiger | extern (AT) | 4 | 2,0 / 3,0 / 5,0 AT | A-30 | alle |
| 6 | Wareneingang und Stichprobenprüfung | Fulfillment | extern (AT) | 5 | 1,0 / 2,0 / 3,0 AT | A-29 | alle |
| 6b | Qualitätsfreigabe | R2 Jannik | intern (h) | 6 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 7 | Bestand aktualisieren und verfügbar melden | System | Echtzeit (h) | 6b | 6 / 12 / 30 min | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Bestandsprüfung und Bedarfsplanung<br/><i>R2 Jannik · 1,0 / 2,0 / 4,0 h</i>"]
    s2["2 Bestellung beim Fertiger<br/><i>R2 Jannik · 0,50 / 1,0 / 2,0 h</i>"]
    s3["3 Auftragsbestätigung<br/><i>Fertiger · 1,0 / 2,0 / 5,0 AT</i>"]
    s4["4 Fertigung<br/><i>Fertiger · 20,0 / 30,0 / 50,0 AT</i>"]
    s5["5 Versand an das Fulfillment<br/><i>Fertiger · 2,0 / 3,0 / 5,0 AT</i>"]
    s6["6 Wareneingang und Stichprobenprüfung<br/><i>Fulfillment · 1,0 / 2,0 / 3,0 AT</i>"]
    s6b["6b Qualitätsfreigabe<br/><i>R2 Jannik · 0,50 / 1,0 / 2,0 h</i>"]
    s7["7 Bestand aktualisieren und verfügbar melden<br/><i>System · 6 / 12 / 30 min</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s6b
    s6b --> s7
    class s1,s2,s6b ki
    class s3,s4,s5,s6 ke
    class s7 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s6b,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### K16

**K16 Marketing- und Kommunikationskampagne**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Kern · Pilot, Skalierung |
| Ziel | Botschaften rechtssicher planen, umsetzen und auswerten. |
| Auslöser | Phasenziel (A-06, Fahrerziel), Pilotstart. |
| Ergebnis | Ausgespielte Kampagne, Kennzahlen, Lernpunkte für die nächste. |
| Verantwortlich | R4 Gregor · Entscheidung: R4, Freigabe R6 |
| Partner und Dritte | Agentur oder Druck |
| Schnittstellen zu | K1, K3, M3, U3 |
| Varianten (Wege) | 1) Online (Social, Stores); 2) Print und Vor-Ort-Material |
| Kennzahlen (Qualität) | Kosten je aktivem Anbieter (A-24): im Pilot messen; Zeit von Idee bis Start: Vorschlag ≤ 41 Tage (realistisch, normal, Variante „Online“) |
| Risiken und Fehlerfälle | Unzulässige Werbeaussage (Abmahnung); Marke ungeklärt; Streuverlust. |
| Änderung bei Skalierung | Ab Skalierung: Agentur, Always-on-Marketing. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 16,1 Tage / 41 Tage / 108 Tage (3,5 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Ziel, Zielgruppe und Botschaft festlegen | R4 Gregor | intern (h) | – | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 2 | Inhalte und Material erstellen | R4 Gregor | intern (h) | 1 | 6,0 / 12,0 / 24,0 h | A-27 | alle |
| 3 | Gestaltung und Druck extern | Agentur/Druck | extern (AT) | 2 | 3,0 / 7,0 / 14,0 AT | A-29 | Print und Vor-Ort-Material |
| 4 | Werberechtliche Prüfung (Preisversprechen, „erste“, „einzige“) | R6 Ben | intern (h) | 2, 3 | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 5a | Warten bis zum Gruppentermin (Freigabe) | Gruppe | Frist/Wartezeit (KT) | 4 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 5b | Freigabe | Gruppe | Echtzeit (h) | 5a | 1,0 / 1,5 / 2,0 h | A-27 | alle |
| 6 | Kampagne aufsetzen und ausspielen (online) | R4 Gregor | intern (h) | 5b | 2,0 / 4,0 / 8,0 h | A-27 | Online |
| 6b | Verteilung vor Ort | R3 Niclas | intern (h) | 5b | 4,0 / 8,0 / 16,0 h | A-27 | Print und Vor-Ort-Material |
| 7 | Laufzeit und Wirkung beobachten | System | Frist/Wartezeit (KT) | 6, 6b | 7,0 / 14,0 / 28,0 KT | A-28 | alle |
| 8 | Auswertung (Reichweite, Kosten je Anbieter und Fahrer: A-24, A-25) | R4/R5 | intern (h) | 7 | 2,0 / 4,0 / 8,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Ziel, Zielgruppe und Botschaft festlegen<br/><i>R4 Gregor · 2,0 / 4,0 / 8,0 h</i>"]
    s2["2 Inhalte und Material erstellen<br/><i>R4 Gregor · 6,0 / 12,0 / 24,0 h</i>"]
    s3["3 Gestaltung und Druck extern<br/><i>Agentur/Druck · 3,0 / 7,0 / 14,0 AT</i><br/><b>nur: Print und Vor-Ort-Material</b>"]
    s4["4 Werberechtliche Prüfung (Preisversprechen, „erste“, „einzige“)<br/><i>R6 Ben · 1,0 / 2,0 / 4,0 h</i>"]
    s5a["5a Warten bis zum Gruppentermin (Freigabe)<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s5b["5b Freigabe<br/><i>Gruppe · 1,0 / 1,5 / 2,0 h</i>"]
    s6["6 Kampagne aufsetzen und ausspielen (online)<br/><i>R4 Gregor · 2,0 / 4,0 / 8,0 h</i><br/><b>nur: Online</b>"]
    s6b["6b Verteilung vor Ort<br/><i>R3 Niclas · 4,0 / 8,0 / 16,0 h</i><br/><b>nur: Print und Vor-Ort-Material</b>"]
    s7["7 Laufzeit und Wirkung beobachten<br/><i>System · 7,0 / 14,0 / 28,0 KT</i>"]
    s8["8 Auswertung (Reichweite, Kosten je Anbieter und Fahrer: A-24, A-25)<br/><i>R4/R5 · 2,0 / 4,0 / 8,0 h</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s4
    s3 --> s4
    s4 --> s5a
    s5a --> s5b
    s5b --> s6
    s5b --> s6b
    s6 --> s7
    s6b --> s7
    s7 --> s8
    class s1,s2,s4,s6,s6b,s8 ki
    class s3 ke
    class s5a,s7 kc
    class s5b ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s5b,s1,s6,s2,s5a,s8,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U1

**U1 Gründung und Rechtsform**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Aufbau |
| Ziel | Das Unternehmen rechtswirksam gründen (Haftungsbeschränkung, Verträge, Konten). |
| Auslöser | Beschluss Rechtsform. |
| Ergebnis | Eingetragene Gesellschaft, Gewerbe angemeldet, steuerlich erfasst, Geschäftskonto. |
| Verantwortlich | R6 Ben · Entscheidung: Gruppe |
| Partner und Dritte | Notar, Kanzlei, Bank, Registergericht, Gewerbeamt, Finanzamt |
| Schnittstellen zu | U2, M5, U5 |
| Varianten (Wege) | 1) Individueller Gesellschaftsvertrag (6 Gesellschafter); 2) Musterprotokoll (höchstens 3 Gesellschafter) |
| Kennzahlen (Qualität) | Dauer bis zur Eintragung (Vergleich Ratgeber: vier bis acht Wochen): Vorschlag ≤ 78 Tage (2,6 Mon.) (realistisch, normal, Variante „Individueller Gesellschaftsvertrag“); Pflichtanmeldungen vollständig: 100 % |
| Risiken und Fehlerfälle | Handeln vor der Eintragung (persönliche Haftung); Notartermin verzögert; Musterprotokoll bei 6 Gesellschaftern nicht zulässig. |
| Änderung bei Skalierung | Bei Kapitalrunden: Satzungsänderung und Gesellschaftervereinbarung (separater Prozess). |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 33 Tage / 78 Tage (2,6 Mon.) / 203 Tage (6,7 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1a | Rechtsform vorbereiten (Optionen, Haftung, Förderfähigkeit) | R6 Ben | intern (h) | – | 6,0 / 12,0 / 24,0 h | A-27 | alle |
| 1b | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 1a | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 1c | Beschluss Rechtsform | Gruppe | Echtzeit (h) | 1b | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 2 | Gesellschaftsvertrag entwerfen oder Muster ausfüllen | R6 Ben | intern (h) | 1c | 10,0 / 20,0 / 40,0 h | A-27+Q-12 | alle |
| 3 | Prüfung durch die Kanzlei | Kanzlei | extern (AT) | 2 | 3,0 / 5,0 / 10,0 AT | A-29 | Individueller Gesellschaftsvertrag |
| 4 | Notartermin vereinbaren (Engpass, Wartezeit) | Notar | Frist/Wartezeit (KT) | 2, 3 | 3,0 / 10,0 / 21,0 KT | S-01+A-31 | alle |
| 5 | Bankkonto eröffnen und Stammkapital einzahlen (parallel) | Bank | extern (AT) | 2 | 3,0 / 7,0 / 15,0 AT | S-01+A-31 | alle |
| 6 | Beurkundung beim Notar (alle Gesellschafter) | Notar | Echtzeit (h) | 4 | 1,5 / 2,0 / 3,0 h | A-31 | alle |
| 7 | Handelsregisteranmeldung durch den Notar | Notar | extern (AT) | 5, 6 | 1,0 / 2,0 / 5,0 AT | A-31 | alle |
| 8 | Eintragung durch das Registergericht (Gesellschaft entsteht erst jetzt) | Registergericht | extern (AT) | 7 | 3,0 / 5,0 / 15,0 AT | S-01 | alle |
| 9 | Gewerbeanmeldung | Gewerbeamt | extern (AT) | 8 | 1,0 / 3,0 / 7,0 AT | A-31 | alle |
| 10a | Fragebogen zur steuerlichen Erfassung | R5 Tim | intern (h) | 8 | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 10b | Steuernummer durch das Finanzamt | Finanzamt | extern (AT) | 10a | 5,0 / 10,0 / 25,0 AT | A-31 | alle |
| 11 | Folgeanmeldungen (z. B. Transparenzregister, IHK, Unfallversicherung; Liste mit Steuerberatung) | R6 Ben | intern (h) | 8 | 2,0 / 4,0 / 8,0 h | A-27 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1a["1a Rechtsform vorbereiten (Optionen, Haftung, Förderfähigkeit)<br/><i>R6 Ben · 6,0 / 12,0 / 24,0 h</i>"]
    s1b["1b Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s1c["1c Beschluss Rechtsform<br/><i>Gruppe · 2,0 / 3,0 / 5,0 h</i>"]
    s2["2 Gesellschaftsvertrag entwerfen oder Muster ausfüllen<br/><i>R6 Ben · 10,0 / 20,0 / 40,0 h</i>"]
    s3["3 Prüfung durch die Kanzlei<br/><i>Kanzlei · 3,0 / 5,0 / 10,0 AT</i><br/><b>nur: Individueller Gesellschaftsvertrag</b>"]
    s4["4 Notartermin vereinbaren (Engpass, Wartezeit)<br/><i>Notar · 3,0 / 10,0 / 21,0 KT</i>"]
    s5["5 Bankkonto eröffnen und Stammkapital einzahlen (parallel)<br/><i>Bank · 3,0 / 7,0 / 15,0 AT</i>"]
    s6["6 Beurkundung beim Notar (alle Gesellschafter)<br/><i>Notar · 1,5 / 2,0 / 3,0 h</i>"]
    s7["7 Handelsregisteranmeldung durch den Notar<br/><i>Notar · 1,0 / 2,0 / 5,0 AT</i>"]
    s8["8 Eintragung durch das<br/>Registergericht (Gesellschaft<br/>entsteht erst jetzt)<br/><i>Registergericht · 3,0 / 5,0 / 15,0 AT</i>"]
    s9["9 Gewerbeanmeldung<br/><i>Gewerbeamt · 1,0 / 3,0 / 7,0 AT</i>"]
    s10a["10a Fragebogen zur steuerlichen Erfassung<br/><i>R5 Tim · 2,0 / 4,0 / 6,0 h</i>"]
    s10b["10b Steuernummer durch das Finanzamt<br/><i>Finanzamt · 5,0 / 10,0 / 25,0 AT</i>"]
    s11["11 Folgeanmeldungen (z. B.<br/>Transparenzregister, IHK,<br/>Unfallversicherung; Liste mit<br/>Steuerberatung)<br/><i>R6 Ben · 2,0 / 4,0 / 8,0 h</i>"]
    s1a --> s1b
    s1b --> s1c
    s1c --> s2
    s2 --> s3
    s2 --> s4
    s3 --> s4
    s2 --> s5
    s4 --> s6
    s5 --> s7
    s6 --> s7
    s7 --> s8
    s8 --> s9
    s8 --> s10a
    s10a --> s10b
    s8 --> s11
    class s1a,s2,s10a,s11 ki
    class s1b,s4 kc
    class s1c,s6 ka
    class s3,s5,s7,s8,s9,s10b ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1b,s6,s10a,s2,s8,s1c,s4,s7,s1a,s10b crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U2

**U2 Marke und Kennzeichen (Prüfung bis Eintragung)**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Aufbau |
| Ziel | Den Namen rechtlich prüfen, sichern und die Marke eintragen lassen. |
| Auslöser | Namensvorschlag (WallShare, Fallback: Ladenachbar, Steckplatz). |
| Ergebnis | Gesicherte Domains und angemeldete, eingetragene Marke. |
| Verantwortlich | R4 Gregor · Entscheidung: Gruppe |
| Partner und Dritte | Anwalt, DPMA |
| Schnittstellen zu | K16, U1, U3 |
| Varianten (Wege) | 1) Wortmarke national (DPMA) |
| Kennzahlen (Qualität) | Zeit bis zur Anmeldung: Vorschlag ≤ 227 Tage (7,5 Mon.) (realistisch, normal, Variante „Wortmarke national“); Widersprüche gegen die Marke: 0 |
| Risiken und Fehlerfälle | Namenskonflikt (WallShare GmbH Berlin); Widerspruch Dritter; Domain vergeben. |
| Änderung bei Skalierung | Ab DACH-Plänen: EU-Marke und Auslandsklassen. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 191 Tage (6,3 Mon.) / 227 Tage (7,5 Mon.) / 388 Tage (12,8 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Namensrecherche (DPMA, EUIPO, WIPO, Handelsregister, Domains, Stores) | R4 Gregor | intern (h) | – | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 2 | Anwaltliche Ersteinschätzung zur Verwechslungsgefahr | Anwalt | extern (AT) | 1 | 3,0 / 7,0 / 14,0 AT | A-29 | alle |
| 3a | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 2 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 3b | Gruppenentscheid Name und Claim | Gruppe | Echtzeit (h) | 3a | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 4 | Domains und Social-Media-Namen sichern | R4 Gregor | intern (h) | 3b | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 5 | Anmeldung beim DPMA (Klassen, Gebühr) | R6 Ben | intern (h) | 3b | 2,0 / 3,0 / 5,0 h | A-27 | alle |
| 6 | Prüfung und Eintragung durch das DPMA (3 bis 4 Monate, bis 8 Monate; Schutz ab Anmeldetag) | DPMA | extern (AT) | 5 | 65,0 / 80,0 / 170,0 AT | S-02 | alle |
| 7 | Widerspruchsfrist nach Veröffentlichung (drei Monate) | Dritte | Frist/Wartezeit (KT) | 6 | 91,0 / 91,0 / 91,0 KT | Q-10 | alle |
| 8 | Abschluss und Markenüberwachung einrichten | R6 Ben | intern (h) | 7 | 0,50 / 1,0 / 2,0 h | A-27 | alle |

```mermaid
flowchart TD
    s1["1 Namensrecherche (DPMA, EUIPO,<br/>WIPO, Handelsregister, Domains,<br/>Stores)<br/><i>R4 Gregor · 4,0 / 8,0 / 16,0 h</i>"]
    s2["2 Anwaltliche Ersteinschätzung zur Verwechslungsgefahr<br/><i>Anwalt · 3,0 / 7,0 / 14,0 AT</i>"]
    s3a["3a Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s3b["3b Gruppenentscheid Name und Claim<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i>"]
    s4["4 Domains und Social-Media-Namen sichern<br/><i>R4 Gregor · 1,0 / 2,0 / 4,0 h</i>"]
    s5["5 Anmeldung beim DPMA (Klassen, Gebühr)<br/><i>R6 Ben · 2,0 / 3,0 / 5,0 h</i>"]
    s6["6 Prüfung und Eintragung durch das<br/>DPMA (3 bis 4 Monate, bis 8 Monate;<br/>Schutz ab Anmeldetag)<br/><i>DPMA · 65,0 / 80,0 / 170,0 AT</i>"]
    s7["7 Widerspruchsfrist nach Veröffentlichung (drei Monate)<br/><i>Dritte · 91,0 / 91,0 / 91,0 KT</i>"]
    s8["8 Abschluss und Markenüberwachung einrichten<br/><i>R6 Ben · 0,50 / 1,0 / 2,0 h</i>"]
    s1 --> s2
    s2 --> s3a
    s3a --> s3b
    s3b --> s4
    s3b --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    class s1,s4,s5,s8 ki
    class s2,s6 ke
    class s3a,s7 kc
    class s3b ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s1,s6,s2,s5,s8,s3b,s3a,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U3

**U3 Verträge und AGB (Erstellung und Änderung)**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Aufbau, Pilot, Skalierung |
| Ziel | Nutzungs-, Anbieter-, Pfand- und Partnerverträge sowie AGB rechtssicher erstellen und pflegen. |
| Auslöser | Neuer Regelungsbedarf, Rechtsänderung, Partnerwechsel. |
| Ergebnis | Gültige Verträge und AGB, veröffentlicht, Einwilligungen eingeholt. |
| Verantwortlich | R6 Ben · Entscheidung: R6, Freigabe Gruppe |
| Partner und Dritte | Kanzlei |
| Schnittstellen zu | M4, M5, K13, U7 |
| Varianten (Wege) | 1) Neuerstellung; 2) Änderung |
| Kennzahlen (Qualität) | Zeit von Bedarf bis Veröffentlichung: Vorschlag ≤ 52 Tage (realistisch, normal, Variante „Neuerstellung“); Aktuelle Verträge je Partner: 100 % |
| Risiken und Fehlerfälle | Klauseln unwirksam; Pfand und Reservierungsgebühr rechtlich ungeklärt (Z-11). |
| Änderung bei Skalierung | Ab Skalierung: Vertragsmanagement-Werkzeug. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 20 Tage / 52 Tage / 139 Tage (4,6 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Regelungsbedarf klären (Pfand, Haftung, Gebühr, Datenschutz) | R6 Ben | intern (h) | – | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 2 | Entwurf | R6 Ben | intern (h) | 1 | 12,0 / 24,0 / 48,0 h | A-27 | alle |
| 3 | Kanzleiprüfung | Kanzlei | extern (AT) | 2 | 5,0 / 10,0 / 20,0 AT | A-29 | alle |
| 4 | Datenschutz-Check (Auftragsverarbeitung, Einwilligungen) | R6 Ben | intern (h) | 2 | 2,0 / 4,0 / 8,0 h | A-27+Q-14 | alle |
| 5a | Einarbeitung der Hinweise | R6 Ben | intern (h) | 3, 4 | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 5b | Warten bis zum Gruppentermin (Freigabe) | Gruppe | Frist/Wartezeit (KT) | 5a | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 6 | Veröffentlichung in App und Website | R1 Damian | intern (h) | 5b | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 7 | Neu-Einwilligung der Bestandsnutzer | Nutzer | Frist/Wartezeit (KT) | 6 | 14,0 / 30,0 / 60,0 KT | A-32 | Änderung |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Regelungsbedarf klären (Pfand, Haftung, Gebühr, Datenschutz)<br/><i>R6 Ben · 3,0 / 6,0 / 12,0 h</i>"]
    s2["2 Entwurf<br/><i>R6 Ben · 12,0 / 24,0 / 48,0 h</i>"]
    s3["3 Kanzleiprüfung<br/><i>Kanzlei · 5,0 / 10,0 / 20,0 AT</i>"]
    s4["4 Datenschutz-Check (Auftragsverarbeitung, Einwilligungen)<br/><i>R6 Ben · 2,0 / 4,0 / 8,0 h</i>"]
    s5a["5a Einarbeitung der Hinweise<br/><i>R6 Ben · 2,0 / 4,0 / 6,0 h</i>"]
    s5b["5b Warten bis zum Gruppentermin (Freigabe)<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s6["6 Veröffentlichung in App und Website<br/><i>R1 Damian · 2,0 / 4,0 / 8,0 h</i>"]
    s7["7 Neu-Einwilligung der Bestandsnutzer<br/><i>Nutzer · 14,0 / 30,0 / 60,0 KT</i><br/><b>nur: Änderung</b>"]
    s1 --> s2
    s2 --> s3
    s2 --> s4
    s3 --> s5a
    s4 --> s5a
    s5a --> s5b
    s5b --> s6
    s6 --> s7
    class s1,s2,s4,s5a,s6 ki
    class s3 ke
    class s5b,s7 kc
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s5b,s1,s6,s2,s5a crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U4

**U4 Regulatorische Anmeldungen (Verpackung, Elektrogeräte, Ladepunkte)**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Aufbau |
| Ziel | Pflichten klären und die nötigen Registrierungen vor dem ersten Versand erledigen. |
| Auslöser | Gadget-Konzept steht (K14), Gate N-3. |
| Ergebnis | Pflichtenliste, Registrierungen, Nachweise. |
| Verantwortlich | R6 Ben · Entscheidung: R6 |
| Partner und Dritte | Kanzlei, Behörden und Register |
| Schnittstellen zu | K14, K15, M4 |
| Varianten (Wege) | 1) Standard |
| Kennzahlen (Qualität) | Registrierungen vor erstem Versand: 100 % |
| Risiken und Fehlerfälle | Vertriebsverbot bei fehlender Registrierung; Zuständigkeit unklar. |
| Änderung bei Skalierung | Ab Skalierung: jährliche Meldungen im Kalender. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 19,6 Tage / 53 Tage / 136 Tage (4,5 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Pflichtenliste erstellen (Verpackungsgesetz, ElektroG, Batterien, Ladepunkt-Anzeige) | R6 Ben | intern (h) | – | 6,0 / 12,0 / 24,0 h | A-27 | alle |
| 2 | Rechtsauskunft oder Beratung | Kanzlei/Behörde | extern (AT) | 1 | 5,0 / 10,0 / 20,0 AT | A-31 | alle |
| 3a | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 2 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 3b | Entscheidung: Wer ist Verpflichteter (wir oder Fulfillment)? | Gruppe | Echtzeit (h) | 3a | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 4 | Registrierung (LUCID, stiftung ear, ggf. Batterien) | R6 Ben | intern (h) | 3b | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 5 | Bestätigung der Stelle | Behörde | extern (AT) | 4 | 3,0 / 10,0 / 30,0 AT | A-31 | alle |
| 6 | Nachweise ablegen, Fristen in den Kalender | R6 Ben | intern (h) | 5 | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 7 | Anzeige von Ladepunkten, falls zutreffend | R6 Ben | intern (h) | 3b | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 8 | Bestätigung der Behörde | Behörde | extern (AT) | 7 | 5,0 / 15,0 / 40,0 AT | A-31 | alle |

```mermaid
flowchart TD
    s1["1 Pflichtenliste erstellen<br/>(Verpackungsgesetz, ElektroG,<br/>Batterien, Ladepunkt-Anzeige)<br/><i>R6 Ben · 6,0 / 12,0 / 24,0 h</i>"]
    s2["2 Rechtsauskunft oder Beratung<br/><i>Kanzlei/Behörde · 5,0 / 10,0 / 20,0 AT</i>"]
    s3a["3a Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s3b["3b Entscheidung: Wer ist Verpflichteter (wir oder Fulfillment)?<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i>"]
    s4["4 Registrierung (LUCID, stiftung ear, ggf. Batterien)<br/><i>R6 Ben · 3,0 / 6,0 / 12,0 h</i>"]
    s5["5 Bestätigung der Stelle<br/><i>Behörde · 3,0 / 10,0 / 30,0 AT</i>"]
    s6["6 Nachweise ablegen, Fristen in den Kalender<br/><i>R6 Ben · 1,0 / 2,0 / 3,0 h</i>"]
    s7["7 Anzeige von Ladepunkten, falls zutreffend<br/><i>R6 Ben · 2,0 / 4,0 / 8,0 h</i>"]
    s8["8 Bestätigung der Behörde<br/><i>Behörde · 5,0 / 15,0 / 40,0 AT</i>"]
    s1 --> s2
    s2 --> s3a
    s3a --> s3b
    s3b --> s4
    s4 --> s5
    s5 --> s6
    s3b --> s7
    s7 --> s8
    class s1,s4,s6,s7 ki
    class s2,s5,s8 ke
    class s3a kc
    class s3b ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s1,s2,s8,s3b,s3a,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U5

**U5 Buchhaltung und Steuern**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Pilot, Skalierung |
| Ziel | Belege sammeln, buchen und Steuern fristgerecht anmelden. |
| Auslöser | Monatsende bzw. Jahresende. |
| Ergebnis | Gebuchte Monatsdaten, abgegebene Voranmeldung, Jahresabschluss. |
| Verantwortlich | R5 Tim · Entscheidung: R5 |
| Partner und Dritte | Steuerberatung |
| Schnittstellen zu | K6, M2, U1 |
| Varianten (Wege) | 1) Monat (Umsatzsteuer-Voranmeldung); 2) Jahresabschluss |
| Kennzahlen (Qualität) | Abgabe bis zum zehnten Tag: 100 %; Fehler je Voranmeldung: 0 |
| Risiken und Fehlerfälle | Frist verpasst; Belege fehlen; Steuerstatus der Anbieter ungeklärt (N-7). |
| Änderung bei Skalierung | Ab Skalierung: Buchhaltungssoftware, monatlicher Abschluss. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 5,4 Tage / 14,0 Tage / 28 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Belege sammeln und Exporte ziehen (Zahlungsdienstleister, Stores, Fulfillment) | R5 Tim | intern (h) | – | 2,0 / 4,0 / 6,0 h | A-27 | alle |
| 2 | Daten an die Steuerberatung übergeben | R5 Tim | intern (h) | 1 | 0,50 / 1,0 / 2,0 h | A-27 | alle |
| 3 | Buchung und Vorbereitung der Voranmeldung | Steuerberatung | extern (AT) | 2 | 2,0 / 5,0 / 8,0 AT | A-29 | Monat |
| 3j | Bilanz und GuV erstellen | Steuerberatung | extern (AT) | 2 | 15,0 / 25,0 / 45,0 AT | A-29 | Jahresabschluss |
| 4 | Prüfung und Freigabe | R5 Tim | intern (h) | 3, 3j | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 5 | Abgabe der Voranmeldung (Frist: 10. Tag nach Ablauf des Zeitraums) | R5 Tim | intern (h) | 4 | 0,25 / 0,50 / 1,0 h | Q-13+A-27 | Monat |
| 5j | Feststellung durch die Gruppe | Gruppe | Echtzeit (h) | 4 | 1,0 / 2,0 / 3,0 h | A-27 | Jahresabschluss |

```mermaid
flowchart TD
    s1["1 Belege sammeln und Exporte ziehen<br/>(Zahlungsdienstleister, Stores,<br/>Fulfillment)<br/><i>R5 Tim · 2,0 / 4,0 / 6,0 h</i>"]
    s2["2 Daten an die Steuerberatung übergeben<br/><i>R5 Tim · 0,50 / 1,0 / 2,0 h</i>"]
    s3["3 Buchung und Vorbereitung der Voranmeldung<br/><i>Steuerberatung · 2,0 / 5,0 / 8,0 AT</i><br/><b>nur: Monat</b>"]
    s3j["3j Bilanz und GuV erstellen<br/><i>Steuerberatung · 15,0 / 25,0 / 45,0 AT</i><br/><b>nur: Jahresabschluss</b>"]
    s4["4 Prüfung und Freigabe<br/><i>R5 Tim · 1,0 / 2,0 / 3,0 h</i>"]
    s5["5 Abgabe der Voranmeldung (Frist: 10. Tag nach Ablauf des Zeitraums)<br/><i>R5 Tim · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Monat</b>"]
    s5j["5j Feststellung durch die Gruppe<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i><br/><b>nur: Jahresabschluss</b>"]
    s1 --> s2
    s2 --> s3
    s2 --> s3j
    s3 --> s4
    s3j --> s4
    s4 --> s5
    s4 --> s5j
    class s1,s2,s4,s5 ki
    class s3,s3j ke
    class s5j ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s2,s5,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U6

**U6 Förderung und Finanzierung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Aufbau, Pilot |
| Ziel | Fördermittel oder Investorenkapital einwerben (Reihenfolge: Eigenmittel und Förderung, dann Investor; E-6). |
| Auslöser | Kapitalbedarf aus der Kostenstruktur. |
| Ergebnis | Zusage und Mittelabruf bzw. unterzeichnete Beteiligung. |
| Verantwortlich | R5 Tim · Entscheidung: Gruppe |
| Partner und Dritte | Hochschule, Förderstelle, Investor, Kanzlei |
| Schnittstellen zu | M1, M2, U1 |
| Varianten (Wege) | 1) Förderantrag; 2) Investorenrunde |
| Kennzahlen (Qualität) | Zeit von Entscheidung bis Mittelzufluss: Vorschlag ≤ 213 Tage (7,0 Mon.) (realistisch, normal, Variante „Förderantrag“) |
| Risiken und Fehlerfälle | Zusage bleibt aus; Bedingungen (Hochschule, Rechtsform) nicht erfüllt; keine recherchierten Bearbeitungszeiten. |
| Änderung bei Skalierung | Folgerunden (Series A) nicht abgebildet. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 97 Tage (3,2 Mon.) / 213 Tage (7,0 Mon.) / 498 Tage (16,4 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Programm oder Investor auswählen (Kriterien, Fristen) | R5 Tim | intern (h) | – | 6,0 / 12,0 / 24,0 h | A-27 | alle |
| 2 | Voraussetzungen klären (Hochschule, Partner, Rechtsform) | R5 Tim | intern (h) | 1 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 3 | Antrag oder Pitch-Unterlagen erstellen | R5 Tim | intern (h) | 2 | 24,0 / 48,0 / 96,0 h | A-27 | alle |
| 4 | Abstimmung mit Hochschule oder Partner | Hochschule/Partner | extern (AT) | 2 | 5,0 / 10,0 / 20,0 AT | A-31 | alle |
| 5 | Einreichung | R5 Tim | intern (h) | 3, 4 | 1,0 / 2,0 / 4,0 h | A-27 | alle |
| 6 | Prüfung durch Förderstelle oder Investor (inklusive Rückfragen) | Förderstelle/Investor | extern (AT) | 5 | 30,0 / 60,0 / 120,0 AT | A-31 | alle |
| 7 | Entscheid und Verhandlung der Konditionen | Förderstelle/Investor | extern (AT) | 6 | 10,0 / 20,0 / 40,0 AT | A-31 | alle |
| 8 | Vertrag, Zusage und Mittelabruf | R5 Tim | intern (h) | 7 | 4,0 / 8,0 / 16,0 h | A-27 | alle |
| 9 | Auszahlung der Mittel | Förderstelle/Investor | extern (AT) | 8 | 10,0 / 20,0 / 40,0 AT | A-31 | alle |

Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.

```mermaid
flowchart TD
    s1["1 Programm oder Investor auswählen (Kriterien, Fristen)<br/><i>R5 Tim · 6,0 / 12,0 / 24,0 h</i>"]
    s2["2 Voraussetzungen klären (Hochschule, Partner, Rechtsform)<br/><i>R5 Tim · 4,0 / 8,0 / 16,0 h</i>"]
    s3["3 Antrag oder Pitch-Unterlagen erstellen<br/><i>R5 Tim · 24,0 / 48,0 / 96,0 h</i>"]
    s4["4 Abstimmung mit Hochschule oder Partner<br/><i>Hochschule/Partner · 5,0 / 10,0 / 20,0 AT</i>"]
    s5["5 Einreichung<br/><i>R5 Tim · 1,0 / 2,0 / 4,0 h</i>"]
    s6["6 Prüfung durch Förderstelle oder Investor (inklusive Rückfragen)<br/><i>Förderstelle/Investor · 30,0 / 60,0 / 120,0 AT</i>"]
    s7["7 Entscheid und Verhandlung der Konditionen<br/><i>Förderstelle/Investor · 10,0 / 20,0 / 40,0 AT</i>"]
    s8["8 Vertrag, Zusage und Mittelabruf<br/><i>R5 Tim · 4,0 / 8,0 / 16,0 h</i>"]
    s9["9 Auszahlung der Mittel<br/><i>Förderstelle/Investor · 10,0 / 20,0 / 40,0 AT</i>"]
    s1 --> s2
    s2 --> s3
    s2 --> s4
    s3 --> s5
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s7 --> s8
    s8 --> s9
    class s1,s2,s3,s5,s8 ki
    class s4,s6,s7,s9 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s8,s9,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U7

**U7 Datenschutzanfragen und Datenpannen**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Pilot, Skalierung |
| Ziel | Betroffenenrechte fristgerecht erfüllen und Datenschutzverletzungen innerhalb der Meldefrist behandeln. |
| Auslöser | Anfrage eines Betroffenen, Vorfall. |
| Ergebnis | Fristgerechte Antwort bzw. Meldung, Maßnahmen, Dokumentation. |
| Verantwortlich | R6 Ben · Entscheidung: R6 |
| Partner und Dritte | Auftragsverarbeiter (Hosting, Zahlung, Fulfillment), Aufsichtsbehörde |
| Schnittstellen zu | K7, M4, M6, U8 |
| Varianten (Wege) | 1) Auskunfts- oder Löschanfrage; 2) Datenpanne |
| Kennzahlen (Qualität) | Antwort binnen eines Monats: 100 %; Meldung binnen 72 Stunden: 100 % |
| Risiken und Fehlerfälle | Frist verpasst; Auftragsverarbeiter reagiert nicht; keine Bereitschaft am Wochenende. |
| Änderung bei Skalierung | Ab Skalierung: Datenschutzbeauftragter, Ticket-Werkzeug. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 2,1 Tage / 6,1 Tage / 15,4 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Anfrage eingehend, Identität prüfen | R6 Ben | intern (h) | – | 0,25 / 0,50 / 1,0 h | A-27 | Auskunfts- oder Löschanfrage |
| 2 | Daten zusammenstellen (App, Zahlung, Fulfillment, Support) | R1 Damian | intern (h) | 1 | 1,0 / 3,0 / 6,0 h | A-27 | Auskunfts- oder Löschanfrage |
| 2b | Auftragsverarbeiter liefern zu (Unterstützungspflicht) | Auftragsverarbeiter | extern (AT) | 1 | 1,0 / 3,0 / 7,0 AT | Q-14+A-29 | Auskunfts- oder Löschanfrage |
| 3 | Rechtsprüfung (Ausnahmen, Rechte Dritter) | R6 Ben | intern (h) | 2, 2b | 0,50 / 1,0 / 2,0 h | A-27 | Auskunfts- oder Löschanfrage |
| 4 | Antwort versenden (Frist ein Monat, Verlängerung um zwei Monate möglich) | R6 Ben | intern (h) | 3 | 0,25 / 0,50 / 1,0 h | Q-05+A-27 | Auskunfts- oder Löschanfrage |
| 5 | Vorfall erkennen und intern melden | System/Team | Echtzeit (h) | – | 0,50 / 2,0 / 12,0 h | A-28 | Datenpanne |
| 6 | Eindämmen und Beweise sichern | R1 Damian | Echtzeit (h) | 5 | 1,0 / 4,0 / 12,0 h | A-28 | Datenpanne |
| 7 | Risikobewertung und Meldepflicht prüfen | R6 Ben | Echtzeit (h) | 5 | 1,0 / 3,0 / 8,0 h | A-28 | Datenpanne |
| 8 | Meldung an die Aufsichtsbehörde (möglichst binnen 72 Stunden) | R6 Ben | Echtzeit (h) | 6, 7 | 0,50 / 2,0 / 6,0 h | Q-06 | Datenpanne |
| 9 | Betroffene informieren (bei hohem Risiko) | R6 Ben | intern (h) | 8 | 2,0 / 4,0 / 8,0 h | A-27 | Datenpanne |
| 10 | Ursachen und Maßnahmen (→ M3) | R1/R6 | intern (h) | 9 | 4,0 / 8,0 / 16,0 h | A-27 | Datenpanne |

```mermaid
flowchart TD
    s1["1 Anfrage eingehend, Identität prüfen<br/><i>R6 Ben · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Auskunfts- oder Löschanfrage</b>"]
    s2["2 Daten zusammenstellen (App, Zahlung, Fulfillment, Support)<br/><i>R1 Damian · 1,0 / 3,0 / 6,0 h</i><br/><b>nur: Auskunfts- oder Löschanfrage</b>"]
    s2b["2b Auftragsverarbeiter liefern zu (Unterstützungspflicht)<br/><i>Auftragsverarbeiter · 1,0 / 3,0 / 7,0 AT</i><br/><b>nur: Auskunfts- oder Löschanfrage</b>"]
    s3["3 Rechtsprüfung (Ausnahmen, Rechte Dritter)<br/><i>R6 Ben · 0,50 / 1,0 / 2,0 h</i><br/><b>nur: Auskunfts- oder Löschanfrage</b>"]
    s4["4 Antwort versenden (Frist ein<br/>Monat, Verlängerung um zwei Monate<br/>möglich)<br/><i>R6 Ben · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Auskunfts- oder Löschanfrage</b>"]
    s5["5 Vorfall erkennen und intern melden<br/><i>System/Team · 0,50 / 2,0 / 12,0 h</i><br/><b>nur: Datenpanne</b>"]
    s6["6 Eindämmen und Beweise sichern<br/><i>R1 Damian · 1,0 / 4,0 / 12,0 h</i><br/><b>nur: Datenpanne</b>"]
    s7["7 Risikobewertung und Meldepflicht prüfen<br/><i>R6 Ben · 1,0 / 3,0 / 8,0 h</i><br/><b>nur: Datenpanne</b>"]
    s8["8 Meldung an die Aufsichtsbehörde (möglichst binnen 72 Stunden)<br/><i>R6 Ben · 0,50 / 2,0 / 6,0 h</i><br/><b>nur: Datenpanne</b>"]
    s9["9 Betroffene informieren (bei hohem Risiko)<br/><i>R6 Ben · 2,0 / 4,0 / 8,0 h</i><br/><b>nur: Datenpanne</b>"]
    s10["10 Ursachen und Maßnahmen (→ M3)<br/><i>R1/R6 · 4,0 / 8,0 / 16,0 h</i><br/><b>nur: Datenpanne</b>"]
    s1 --> s2
    s1 --> s2b
    s2 --> s3
    s2b --> s3
    s3 --> s4
    s5 --> s6
    s5 --> s7
    s6 --> s8
    s7 --> s8
    s8 --> s9
    s9 --> s10
    class s1,s2,s3,s4,s9,s10 ki
    class s2b ke
    class s5,s6,s7,s8 ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s2b,s3,s4,s1 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U8

**U8 IT-Betrieb und Sicherheit**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Pilot, Skalierung |
| Ziel | Plattform stabil und sicher betreiben: Updates, Störungen, Nachbereitung. |
| Auslöser | Schwachstelle, Update oder Alarm. |
| Ergebnis | Behobene Störung bzw. eingespieltes Update, dokumentierte Nachbereitung. |
| Verantwortlich | R1 Damian · Entscheidung: R1 |
| Partner und Dritte | Hosting, Agentur |
| Schnittstellen zu | K13, U7, M3 |
| Varianten (Wege) | 1) Update (Patch); 2) Störung (Incident) |
| Kennzahlen (Qualität) | Verfügbarkeit der Plattform: Zielwert festlegen; Zeit bis zur Behebung: Vorschlag ≤ 4,9 Tage (realistisch, normal, Variante „Update“) |
| Risiken und Fehlerfälle | Ausfall bei Zahlung oder Reservierung; Sicherheitslücke; Bereitschaft fehlt. |
| Änderung bei Skalierung | Ab Skalierung: 24/7-Monitoring, Notfallrufbereitschaft. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 2,1 Tage / 4,9 Tage / 14,2 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Schwachstelle oder Update erkannt | Hosting/Agentur | Echtzeit (h) | – | 1,0 / 12,0 / 72,0 h | A-27 | Update |
| 2 | Bewertung der Dringlichkeit | R1 Damian | intern (h) | 1 | 0,25 / 0,50 / 1,0 h | A-27 | Update |
| 3 | Test auf Staging | Agentur | extern (AT) | 2 | 1,0 / 2,0 / 5,0 AT | A-29 | Update |
| 4 | Einspielen | Agentur | extern (AT) | 3 | 0,2 / 0,5 / 1,0 AT | A-29 | Update |
| 5 | Verifikation | R1 Damian | intern (h) | 4 | 0,25 / 0,50 / 1,0 h | A-27 | Update |
| 6 | Alarm durch Monitoring | System | Echtzeit (h) | – | 1 / 6 / 30 min | A-27 | Störung |
| 7 | Einstufung und Einsatzleitung | R1 Damian | Echtzeit (h) | 6 | 0,25 / 1,0 / 4,0 h | A-28 | Störung |
| 8 | Behebung | Hosting/Agentur | extern (AT) | 7 | 0,2 / 1,0 / 3,0 AT | A-29 | Störung |
| 9 | Kommunikation an Nutzer | R3 Niclas | intern (h) | 7 | 0,25 / 0,50 / 1,0 h | A-27 | Störung |
| 10 | Nachbereitung (Post-Mortem, → M3) | R1 Damian | intern (h) | 8, 9 | 2,0 / 4,0 / 8,0 h | A-27 | Störung |

```mermaid
flowchart TD
    s1["1 Schwachstelle oder Update erkannt<br/><i>Hosting/Agentur · 1,0 / 12,0 / 72,0 h</i><br/><b>nur: Update</b>"]
    s2["2 Bewertung der Dringlichkeit<br/><i>R1 Damian · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Update</b>"]
    s3["3 Test auf Staging<br/><i>Agentur · 1,0 / 2,0 / 5,0 AT</i><br/><b>nur: Update</b>"]
    s4["4 Einspielen<br/><i>Agentur · 0,2 / 0,5 / 1,0 AT</i><br/><b>nur: Update</b>"]
    s5["5 Verifikation<br/><i>R1 Damian · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Update</b>"]
    s6["6 Alarm durch Monitoring<br/><i>System · 1 / 6 / 30 min</i><br/><b>nur: Störung</b>"]
    s7["7 Einstufung und Einsatzleitung<br/><i>R1 Damian · 0,25 / 1,0 / 4,0 h</i><br/><b>nur: Störung</b>"]
    s8["8 Behebung<br/><i>Hosting/Agentur · 0,2 / 1,0 / 3,0 AT</i><br/><b>nur: Störung</b>"]
    s9["9 Kommunikation an Nutzer<br/><i>R3 Niclas · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Störung</b>"]
    s10["10 Nachbereitung (Post-Mortem, → M3)<br/><i>R1 Damian · 2,0 / 4,0 / 8,0 h</i><br/><b>nur: Störung</b>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s6 --> s7
    s7 --> s8
    s7 --> s9
    s8 --> s10
    s9 --> s10
    class s1,s6,s7 ka
    class s2,s5,s9,s10 ki
    class s3,s4,s8 ke
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s2,s5,s4 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U9

**U9 Teamarbeit: Dokumentenänderung (Git) und Onboarding neuer Mitglieder**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · alle |
| Ziel | Änderungen an Kapiteln und Zahlen nachvollziehbar und mit Review einbringen; neue Mitglieder arbeitsfähig machen. |
| Auslöser | Änderungswunsch oder neues Teammitglied. |
| Ergebnis | Gemergter Pull Request bzw. arbeitsfähiges Teammitglied mit Probe-PR. |
| Verantwortlich | R6 Ben · Entscheidung: R6 |
| Partner und Dritte | GitHub |
| Schnittstellen zu | M1, M3 |
| Varianten (Wege) | 1) Dokumentenänderung per Pull Request; 2) Neues Teammitglied (Onboarding) |
| Kennzahlen (Qualität) | Zeit von PR bis Merge: Vorschlag ≤ 9,8 Tage (realistisch, normal, Variante „Dokumentenänderung per Pull Request“); Änderungen mit Review: 100 % |
| Risiken und Fehlerfälle | Review nicht verfügbar; Geheimnisse im Commit; Konflikte bei gleicher Datei. |
| Änderung bei Skalierung | Ab Teamwachstum: CODEOWNERS und technischer Branch-Schutz (Bezahlplan). |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 2,7 Tage / 9,8 Tage / 34 Tage (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Branch anlegen, `git pull --rebase` | Autor | intern (h) | – | 0,10 / 0,20 / 0,40 h | B-01 | Dokumentenänderung per Pull Request |
| 2 | Änderung erarbeiten | Autor | intern (h) | 1 | 2,0 / 6,0 / 16,0 h | A-27 | Dokumentenänderung per Pull Request |
| 3 | Prüfung vor dem Commit (git status, Quellen, Annahmen-ID) | Autor | intern (h) | 2 | 0,25 / 0,50 / 1,0 h | B-01 | Dokumentenänderung per Pull Request |
| 4 | Signierter Commit und Pull Request | Autor | intern (h) | 3 | 0,25 / 0,50 / 1,0 h | B-01 | Dokumentenänderung per Pull Request |
| 5 | Wartezeit auf Review durch eine andere Person | Reviewer | Frist/Wartezeit (KT) | 4 | 0,5 / 2,0 / 5,0 KT | A-28 | Dokumentenänderung per Pull Request |
| 6 | Review (Quelle, Annahme, Konsistenz) | Reviewer | intern (h) | 5 | 0,50 / 1,0 / 2,0 h | B-01 | Dokumentenänderung per Pull Request |
| 7 | Squash-Merge, Branch löschen | Autor | intern (h) | 6 | 0,10 / 0,20 / 0,40 h | B-01 | Dokumentenänderung per Pull Request |
| 8 | Einladung ins Repository (Schreibrecht) | R6 Ben | intern (h) | – | 0,10 / 0,20 / 0,40 h | B-02 | Neues Teammitglied |
| 9 | Vorbereitung: Git, Zwei-Faktor, SSH-Schlüssel, Signatur (Anleitung: ca. 15 Minuten) | Neues Mitglied | intern (h) | 8 | 0,25 / 0,50 / 1,0 h | B-02 | Neues Teammitglied |
| 10 | Klonen und Onboarding mit Claude, Probe-PR (Anleitung: ca. 5 Minuten) | Neues Mitglied | intern (h) | 9 | 0,10 / 0,25 / 0,50 h | B-02 | Neues Teammitglied |
| 11 | Wartezeit auf Freigabe des Probe-PR | Reviewer | Frist/Wartezeit (KT) | 10 | 0,5 / 2,0 / 5,0 KT | A-28 | Neues Teammitglied |
| 12 | Freigabe des Probe-PR | Reviewer | intern (h) | 11 | 0,25 / 0,50 / 1,0 h | B-02 | Neues Teammitglied |
| 13 | Zuweisung eines Kapitels im Abgabenplan | R6 Ben | intern (h) | 12 | 0,25 / 0,50 / 1,0 h | B-01 | Neues Teammitglied |

```mermaid
flowchart TD
    s1["1 Branch anlegen, git pull --rebase<br/><i>Autor · 0,10 / 0,20 / 0,40 h</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s2["2 Änderung erarbeiten<br/><i>Autor · 2,0 / 6,0 / 16,0 h</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s3["3 Prüfung vor dem Commit (git status, Quellen, Annahmen-ID)<br/><i>Autor · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s4["4 Signierter Commit und Pull Request<br/><i>Autor · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s5["5 Wartezeit auf Review durch eine andere Person<br/><i>Reviewer · 0,5 / 2,0 / 5,0 KT</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s6["6 Review (Quelle, Annahme, Konsistenz)<br/><i>Reviewer · 0,50 / 1,0 / 2,0 h</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s7["7 Squash-Merge, Branch löschen<br/><i>Autor · 0,10 / 0,20 / 0,40 h</i><br/><b>nur: Dokumentenänderung per Pull Request</b>"]
    s8["8 Einladung ins Repository (Schreibrecht)<br/><i>R6 Ben · 0,10 / 0,20 / 0,40 h</i><br/><b>nur: Neues Teammitglied</b>"]
    s9["9 Vorbereitung: Git, Zwei-Faktor,<br/>SSH-Schlüssel, Signatur (Anleitung:<br/>ca. 15 Minuten)<br/><i>Neues Mitglied · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Neues Teammitglied</b>"]
    s10["10 Klonen und Onboarding mit Claude,<br/>Probe-PR (Anleitung: ca. 5 Minuten)<br/><i>Neues Mitglied · 0,10 / 0,25 / 0,50 h</i><br/><b>nur: Neues Teammitglied</b>"]
    s11["11 Wartezeit auf Freigabe des Probe-PR<br/><i>Reviewer · 0,5 / 2,0 / 5,0 KT</i><br/><b>nur: Neues Teammitglied</b>"]
    s12["12 Freigabe des Probe-PR<br/><i>Reviewer · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Neues Teammitglied</b>"]
    s13["13 Zuweisung eines Kapitels im Abgabenplan<br/><i>R6 Ben · 0,25 / 0,50 / 1,0 h</i><br/><b>nur: Neues Teammitglied</b>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> s6
    s6 --> s7
    s8 --> s9
    s9 --> s10
    s10 --> s11
    s11 --> s12
    s12 --> s13
    class s1,s2,s3,s4,s6,s7,s8,s9,s10,s12,s13 ki
    class s5,s11 kc
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s2,s5,s4,s7 crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

### U10

**U10 Preis- und Konditionsänderung**

| Feld | Inhalt |
|---|---|
| Klasse und Phase | Unterstützung · Pilot, Skalierung |
| Ziel | Preisspanne, Provision oder Gebühren nach Datenlage und Rechtsprüfung anpassen. |
| Auslöser | Pilotkennzahl, Wettbewerbsänderung, Kostenänderung. |
| Ergebnis | Neue Konditionen im System, Anbieter informiert, Wirkung geprüft. |
| Verantwortlich | R5 Tim · Entscheidung: Gruppe |
| Partner und Dritte | Kanzlei |
| Schnittstellen zu | M1, K6, U3 |
| Varianten (Wege) | 1) Standard |
| Kennzahlen (Qualität) | Zeit von Anlass bis wirksamer Änderung: Vorschlag ≤ 70 Tage (2,3 Mon.) (realistisch, normal, Variante „Standard“) |
| Risiken und Fehlerfälle | Preisspanne rechtlich unzulässig; Anbieter springen ab. |
| Änderung bei Skalierung | Ab Skalierung: dynamische Preise nur nach Eichrechtsklärung. |
| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | 38 Tage / 70 Tage (2,3 Mon.) / 159 Tage (5,2 Mon.) (Details und weitere Varianten: 05d) |

**Ablauf**

| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |
|---|---|---|---|---|---|---|---|
| 1 | Anlass und Datenbasis (Auslastung, DB I, Wettbewerb) | R5 Tim | intern (h) | – | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 2 | Optionen und Wirkung rechnen | R5 Tim | intern (h) | 1 | 3,0 / 6,0 / 12,0 h | A-27 | alle |
| 3 | Preis- und kartellrechtliche Prüfung | Kanzlei | extern (AT) | 2 | 3,0 / 7,0 / 15,0 AT | A-29 | alle |
| 4a | Warten bis zum Gruppentermin | Gruppe | Frist/Wartezeit (KT) | 3 | 0,0 / 3,0 / 7,0 KT | A-28 | alle |
| 4b | Gruppenentscheid | Gruppe | Echtzeit (h) | 4a | 1,0 / 2,0 / 3,0 h | A-27 | alle |
| 5 | Ankündigung an Anbieter (Frist laut AGB, Annahme) | Anbieter | Frist/Wartezeit (KT) | 4b | 14,0 / 14,0 / 30,0 KT | A-32 | alle |
| 6 | Umstellung im System und Test | R1 Damian | intern (h) | 5 | 2,0 / 4,0 / 8,0 h | A-27 | alle |
| 7 | Wirkung beobachten und prüfen (→ M3) | R5 Tim | Frist/Wartezeit (KT) | 6 | 14,0 / 28,0 / 56,0 KT | A-28 | alle |

```mermaid
flowchart TD
    s1["1 Anlass und Datenbasis (Auslastung, DB I, Wettbewerb)<br/><i>R5 Tim · 3,0 / 6,0 / 12,0 h</i>"]
    s2["2 Optionen und Wirkung rechnen<br/><i>R5 Tim · 3,0 / 6,0 / 12,0 h</i>"]
    s3["3 Preis- und kartellrechtliche Prüfung<br/><i>Kanzlei · 3,0 / 7,0 / 15,0 AT</i>"]
    s4a["4a Warten bis zum Gruppentermin<br/><i>Gruppe · 0,0 / 3,0 / 7,0 KT</i>"]
    s4b["4b Gruppenentscheid<br/><i>Gruppe · 1,0 / 2,0 / 3,0 h</i>"]
    s5["5 Ankündigung an Anbieter (Frist laut AGB, Annahme)<br/><i>Anbieter · 14,0 / 14,0 / 30,0 KT</i>"]
    s6["6 Umstellung im System und Test<br/><i>R1 Damian · 2,0 / 4,0 / 8,0 h</i>"]
    s7["7 Wirkung beobachten und prüfen (→ M3)<br/><i>R5 Tim · 14,0 / 28,0 / 56,0 KT</i>"]
    s1 --> s2
    s2 --> s3
    s3 --> s4a
    s4a --> s4b
    s4b --> s5
    s5 --> s6
    s6 --> s7
    class s1,s2,s6 ki
    class s3 ke
    class s4a,s5,s7 kc
    class s4b ka
    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E
    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E
    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E
    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E
    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E
    class s3,s1,s6,s4b,s2,s5,s7,s4a crit
    classDef crit stroke:#B0503B,stroke-width:4px
```

