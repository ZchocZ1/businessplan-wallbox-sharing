# -*- coding: utf-8 -*-
"""Ausgabeteil: schreibt kapitel/05c, 05d, 05e und die Grafiken aus den Daten und dem Rechenmodell."""
import os
import math
from datetime import date, timedelta

from PIL import Image, ImageDraw, ImageFont

import durchlaufzeit_rechner as R_
from durchlaufzeit_rechner import (P, PROC, PROGRAMM, A36, total, results, fmt, fmtr, dec, native, programm,
                                   evidence_counts, ROOT, H_WEEK, KIND)
from durchlaufzeit_daten import R

START = date(2026, 12, 1)  # Annahme: Beginn des Aufbaus (A-22)
FD = '/Users/bengerlach/.claude/skills/canvas-design/canvas-fonts/'
GR = os.path.join(ROOT, 'praesentation/grafiken')

PARTNER_OF = {
    'Zahlungsdienstleister': 'Zahlungsdienstleister', 'Fulfillment': 'Fulfillment', 'Paketdienst': 'Paketdienst',
    'Versicherer': 'Versicherer', 'Agentur': 'Agentur und Hosting', 'Hosting/Agentur': 'Agentur und Hosting',
    'Entwicklungsdienstleister': 'Entwicklungsdienstleister Gadget', 'Fertiger': 'Fertiger', 'Fertiger/Fulfillment': 'Fertiger',
    'Prüfstelle': 'Prüfstellen und Eichbehörde', 'Prüflabor': 'Prüfstellen und Eichbehörde', 'Eichbehörde': 'Prüfstellen und Eichbehörde',
    'Hersteller': 'Wallbox-Hersteller', 'Elektriker': 'Elektriker und Installateure',
    'Apple': 'App-Stores', 'Google': 'App-Stores', 'Tester': 'App-Stores',
    'Kanzlei': 'Kanzlei', 'Kanzlei/Behörde': 'Kanzlei', 'Anwalt': 'Kanzlei', 'Steuerberatung': 'Steuerberatung',
    'Auftragsverarbeiter': 'Auftragsverarbeiter (Datenschutz)',
    'Notar': 'Notar, Bank und Ämter', 'Bank': 'Notar, Bank und Ämter', 'Registergericht': 'Notar, Bank und Ämter',
    'Gewerbeamt': 'Notar, Bank und Ämter', 'Finanzamt': 'Notar, Bank und Ämter', 'DPMA': 'Notar, Bank und Ämter', 'Behörde': 'Notar, Bank und Ämter',
    'Hochschule/Partner': 'Förderstellen, Hochschule, Investoren', 'Förderstelle/Investor': 'Förderstellen, Hochschule, Investoren',
    'Agentur/Druck': 'Agentur und Hosting', 'alter Partner': 'Partner im Wechsel',
}
GROUPS = [
    ('Technik', ['Agentur und Hosting', 'Entwicklungsdienstleister Gadget', 'Fertiger', 'Prüfstellen und Eichbehörde', 'App-Stores']),
    ('Abwicklung', ['Zahlungsdienstleister', 'Fulfillment', 'Paketdienst', 'Versicherer']),
    ('Vertrieb und Service', ['Wallbox-Hersteller', 'Elektriker und Installateure', 'Vertriebspartner (PV-Installateure, Stadtwerke, Hausverwaltungen)']),
    ('Beratung und Ämter', ['Kanzlei', 'Steuerberatung', 'Auftragsverarbeiter (Datenschutz)', 'Notar, Bank und Ämter', 'Förderstellen, Hochschule, Investoren']),
]


def partner_steps():
    out = {}
    for p in P:
        for st in p.steps:
            g = PARTNER_OF.get(st.owner)
            if st.owner == 'Partner' and p.id == 'K1':
                g = 'Vertriebspartner (PV-Installateure, Stadtwerke, Hausverwaltungen)'
            if g and st.kind in ('e', 'c'):
                out.setdefault(g, []).append((p, st))
    return out


def d(x):
    return START + timedelta(days=int(round(x)))


def mon(dt):
    return ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'][dt.month - 1] + ' ' + str(dt.year)


def crit_steps(node):
    nid, name, pid, var, subset, preds = node
    if pid is None:
        return []
    tot, ef, path, steps = total(pid, var, 1, 'real', None, subset)
    stm = {s.id: s for s in steps}
    prev, out = 0.0, []
    for sid in path:
        out.append((sid, stm[sid].name, ef[sid] - prev))
        prev = ef[sid]
    return out


FRISTEN = [
    ('Meldung einer Datenpanne an die Aufsichtsbehörde (Schritt 8)', 'U7', 'Datenpanne', '8', 3.0, '72 Stunden', 'Q-06', False),
    ('Antwort auf eine Auskunfts- oder Löschanfrage (gesamter Prozess)', 'U7', 'Auskunfts- oder Löschanfrage', None, 30.0, 'ein Monat', 'Q-05', False),
    ('Umsatzsteuer-Voranmeldung abgegeben (Schritt 5, ab Monatsende)', 'U5', 'Monat (Umsatzsteuer-Voranmeldung)', '5', 10.0, '10. Tag nach Ablauf des Zeitraums', 'Q-13', False),
    ('Prüfung durch den Versicherer (Schritt 7, ab Schadenanzeige)', 'K8', 'Versicherungsfall', '7', 30.0, 'ein Monat, danach Abschlagsanspruch', 'Q-09', True),
    ('Lastschrift-Vorankündigung (Schritt 3b)', 'K6', 'SEPA-Lastschrift', '3b', 14.0, 'mindestens 14 Tage, kürzer vereinbar', 'Q-08', True),
]


def frist_rows():
    rows = []
    for label, pid, var, sid, lim, txt, src, only_step in FRISTEN:
        vals = []
        for k in range(3):
            tot, ef, path, steps = total(pid, var, k, 'real')
            if sid is None:
                v = tot
            elif only_step:
                prevs = [x for x in PROC[pid].steps if x.id == sid][0].preds
                prevs = [p for p in prevs if p in ef]
                v = ef[sid] - (max(ef[p] for p in prevs) if prevs else 0)
            else:
                v = ef[sid]
            vals.append(v)
        if vals[2] <= lim:
            verdict = 'auch im ungünstigen Fall eingehalten'
        elif vals[1] <= lim:
            verdict = 'im Normalfall eingehalten, im ungünstigen Fall **nicht**'
        else:
            verdict = '**im Normalfall verfehlt**: Prozess früher starten oder straffen'
        rows.append('| %s | %s | %s | %s | %s |' % (label, '%s (%s)' % (txt, src), fmtr(*vals), fmt(lim), verdict))
    return rows


def sens_rows():
    cases = [('K7 Support, Standardanfrage: Erstantwort (Schritt 3)', 'K7', 'Standardanfrage', '3'),
             ('K7 Support, Standardanfrage: gesamt', 'K7', 'Standardanfrage', None),
             ('U5 Umsatzsteuer-Voranmeldung abgegeben (Schritt 5)', 'U5', 'Monat (Umsatzsteuer-Voranmeldung)', '5'),
             ('M2 Monatsplanung: gesamt', 'M2', 'Standard', None),
             ('U9 Dokumentenänderung per Pull Request: gesamt', 'U9', 'Dokumentenänderung per Pull Request', None),
             ('K13 Hotfix bis Release: gesamt', 'K13', 'Hotfix', None),
             ('K14 Gadget bis Erstserie (Option A): gesamt', 'K14', 'Option A (Software-Anbindung)', None),
             ('U1 Gründung (6 Gesellschafter): gesamt', 'U1', 'Individueller Gesellschaftsvertrag (6 Gesellschafter)', None)]
    rows = []
    for label, pid, var, sid in cases:
        vals = []
        for hw in (5.0, 7.5, 10.0, 20.0, 40.0):
            tot, ef, path, steps = total(pid, var, 1, 'real', hw)
            vals.append(tot if sid is None else ef[sid])
        rows.append('| %s | %s |' % (label, ' | '.join(fmt(v) for v in vals)))
    return rows


# ================================================================== 05d
def write_05d():
    t = R_.tables_05d()
    prog = t['prog']
    n_all, ev = t['daten_tot']
    pr_i = [x[0] for x in prog['ideal']]
    pr_r = [x[0] for x in prog['real']]
    ef_n, es_n, efs_n, path_n = programm(1, 'real')
    k14 = results('K14', 'Option A (Software-Anbindung)')
    k6k = results('K6', 'Karte')
    k6e = results('K6', 'Erste Auszahlung eines neuen Anbieters')
    k7 = PROC['K7']
    _, ef7, _, _ = total('K7', 'Standardanfrage', 1, 'real')
    _, ef7n, _, _ = total('K7', 'Notfall (Sicherheit, Wallbox blockiert)', 1, 'real')
    k2a = results('K2', 'A Selbstinstallation (offene Schnittstelle)')
    k2c = results('K2', 'C Einbau durch Elektriker (Zähler im Stromkreis)')
    L = []
    a = L.append
    a('# 5d Durchlaufzeiten (Entwurf)')
    a('')
    a('Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-12 (`ABGABENPLAN.md`) · Verantwortlich: Ben')
    a('')
    a('Grundlage: Prozesse in `kapitel/05c-prozesse.md`, Quellen in `recherche/durchlaufzeiten-quellen.md`, Annahmen A-27 bis A-37 in `ANNAHMEN-GLOSSAR.md`, Rechenmodell `finanzen/durchlaufzeit_rechner.py` (Daten: `finanzen/durchlaufzeit_daten.py`). **Alle Tabellen dieser Datei werden aus dem Modell erzeugt.**')
    a('')
    a('## 1 Fragestellung und Kernaussagen')
    a('Gefragt ist die **Durchlaufzeit** jedes Prozesses des Unternehmens (mehrere Prozesse getrennt, je Prozess mehrere Wege), berechnet auf **echten Daten** (belegte Zeiten, Fristen) und, wo diese fehlen, auf **Annahmen mit Spanne**.')
    a('')
    a('1. **Pilotstart (Programm-Netzplan, Abschnitt 7):** Vom Aufbaubeginn bis zum Pilotstart vergehen realistisch **%s** im Normalfall (**%s** im besten, **%s** im ungünstigen Fall). Beginnt der Aufbau am %s (Annahme A-22), liegt der Pilotstart im Normalfall bei **%s**, im besten Fall bei **%s**, im ungünstigen Fall bei **%s**. Ein Pilot **im Jahr 2027** (Beschluss I.2) ist danach nur im besten Fall und nur bei sofortigem Start erreichbar.' % (
        fmt(pr_r[1]), fmt(pr_r[0]), fmt(pr_r[2]), START.strftime('%d.%m.%Y'), mon(d(pr_r[1])), mon(d(pr_r[0])), mon(d(pr_r[2]))))
    a('2. **Engpass ist das Gadget:** Der Weg von der Eichamt-Auskunft über Entwicklung, Prototyp, Feldtest und die beiden Zulassungen bis zur Erstserie (K14, Option A) dauert realistisch **%s** im Normalfall (%s im besten, %s im ungünstigen Fall). Er liegt auf dem kritischen Pfad des Programms; **Entwicklung und die eichrechtliche Konformitätsbewertung** tragen am meisten bei. Diese Zeiten sind **Annahmen** (keine belegte Dauer gefunden, `recherche/durchlaufzeiten-quellen.md`, Abschnitt C).' % (
        fmt(k14[1][1]), fmt(k14[1][0]), fmt(k14[1][2])))
    a('3. **Teamzeit streckt die internen Prozesse** meist um den Faktor 1,5 bis 4 (Streckung je Prozess in Abschnitt 4, Wirkung der Teamzeit in Abschnitt 5; Ausreißer sind kurze Fälle wie die Firmware-Fernlösung K11 mit rund 7×). Beispiel Support: Die Erstantwort auf eine Standardanfrage dauert bei 7,5 Stunden Teamzeit je Woche und Person im Mittel **%s** statt 15 Minuten Arbeit; im Notfall mit Bereitschaftsdienst **%s**. Ohne Bereitschaftsplan ist ein Notfall-Versprechen nicht haltbar.' % (
        fmt(ef7['3']), fmt(ef7n['3n'])))
    a('4. **Echtzeitprozesse laufen in Minuten bis Stunden** (Fahrer-Onboarding, Reservierung und Ladevorgang, Nichtnutzung). Dort entscheidet die Technik der Plattform, nicht die Teamzeit.')
    a('5. **Geld fließt langsam:** Vom Ende eines Ladevorgangs bis zur ersten Auszahlung an einen neuen Anbieter vergehen im Normalfall **%s**, bei laufender monatlicher Auszahlung **%s** (K6, Karte). Grund: Abwicklungszeiten des Zahlungsdienstleisters (belegt, Stripe: 7 Kalendertage zu Beginn, danach 3 Werktage) und der Auszahlungsrhythmus (Annahme A-33). Das ist für die Anbieter-Akquise und die Liquidität relevant.' % (
        fmt(k6e[1][1]), fmt(k6k[1][1])))
    a('6. **Anbieter-Onboarding:** von der Registrierung bis zur Aktivierung realistisch **%s** bei Selbstinstallation und **%s** bei Einbau durch einen Elektriker (K2, Normalfall).' % (fmt(k2a[1][1]), fmt(k2c[1][1])))
    a('7. **Datenbasis:** Von **%d Schritten** stützen sich nur **%d** (%d %%) auf eine belegte Quelle (Q) und %d auf sekundäre Angaben; **%d (%d %%) sind Annahmen**, %d folgen Beschlüssen oder Repo-Regeln. Die Ergebnisse zeigen **Größenordnung und Engpässe, keine Prognose**. Mit Angeboten und Pilotmessungen werden die Annahmen ersetzt.' % (
        n_all, ev['Q'], round(100.0 * ev['Q'] / n_all), ev['S'], ev['A'], round(100.0 * ev['A'] / n_all), ev['B']))
    a('8. **Fristen (Abschnitt 6):** Die Umsatzsteuer-Voranmeldung ist im Normalfall nicht in 10 Tagen erledigt, wenn der Prozess erst am Monatsende beginnt; Datenpanne und Auskunftsanfrage bleiben innerhalb der gesetzlichen Fristen.')
    a('')
    a('## 2 Methode')
    a('**Durchlaufzeit** = Zeit vom Auslöser bis zum Ergebnis eines Prozesses, einschließlich Wartezeiten (nicht nur Bearbeitungszeit). Bei parallelen Teilwegen zählt der **längste Weg (kritischer Pfad)**; alle anderen Wege haben Puffer.')
    a('')
    a('| Baustein | Festlegung |')
    a('|---|---|')
    a('| Prozess und Variante | Jeder Prozess (05c) hat einen oder mehrere Wege (Varianten). Berechnet wird je Variante; Schritte ohne Variantenangabe gelten für alle. |')
    a('| Schrittzeiten | Je Schritt drei Werte: **minimal, normal, maximal** (Szenarien). Das Maximum ist ein ungünstiger, aber möglicher Fall, **keine** Wahrscheinlichkeitsaussage. Minimum, normal und maximum aller Schritte werden gemeinsam angesetzt (keine Wahrscheinlichkeitsrechnung). |')
    a('| Netzplan | Jeder Schritt beginnt, wenn alle Vorgänger fertig sind. Frühestes Ende = Beginn + Dauer. Durchlaufzeit = spätestes Ende aller Schritte; kritischer Pfad = Kette der Vorgänger mit dem spätesten Ende. |')
    a('| **Ideal in Arbeitstagen (AT)** | Das Team arbeitet **Vollzeit** (8 Stunden je Arbeitstag) an einem Schritt; externe Dauern in Arbeitstagen; Kalenderfristen von Kalendertagen auf Arbeitstage umgerechnet (× 5/7); Echtzeitschritte in Stunden ÷ 24. Zeigt die Durchlaufzeit ohne Teamengpass. |')
    a('| **Realistisch in Kalendertagen (KT)** | Interne Schritte: Aufwand in Stunden ÷ Teamverfügbarkeit je Woche × 7 Tage (**A-28**: 10 / 7,5 / 5 Stunden je Woche und Person für minimal / normal / maximal, abgeleitet aus A-05); externe Schritte: Arbeitstage × 7/5; Kalenderfristen unverändert; Echtzeitschritte in Stunden ÷ 24. Zeigt die Durchlaufzeit **mit** Teamengpass und Wochenenden. |')
    a('| Streckung | realistisch (normal) ÷ ideal (normal): Wie viel länger dauert der Prozess durch Teamzeit, Wochenenden und Wartezeiten? |')
    a('| Wartezeit auf Gruppentermin | Entscheidungen der Gruppe brauchen einen Termin: 0 bis 7 Tage, normal 3 Tage (A-28). |')
    a('| Verweise | Ein Schritt kann die Dauer eines anderen Prozesses übernehmen (K14 Schritt 5 = M5 Hardware). |')
    a('| Programm-Netzplan | Prozesse des Aufbaujahres werden mit ihren Abhängigkeiten verknüpft (Abschnitt 7), um die **Dauer bis zum Pilotstart** zu bestimmen. |')
    a('')
    a('**Grenzen:** (1) Der Verantwortliche eines internen Schritts hat die Teamzeit **ausschließlich für diesen Prozess** (optimistisch; parallel laufende Prozesse streuen die Zeit weiter). (2) Fehlerschleifen (Nacharbeit, Wiederholung) sind nur dort modelliert, wo ein eigener Weg beschrieben ist. (3) Kundenreaktionszeiten (A-32) und Partnerzeiten (A-29, A-30, A-31, A-35) sind Annahmen. (4) Minimum, normal und Maximum bilden **drei Szenarien**, keine Verteilung; ein Simulationslauf (Monte Carlo) ist erst sinnvoll, wenn Pilotdaten vorliegen.')
    a('')
    a('## 3 Datenbasis: echte Daten und Annahmen')
    a('Belegte Zeiten (Q) und ihre Fundstellen: `recherche/durchlaufzeiten-quellen.md`. Verwendete belegte Werte: Stripe (Abwicklung 7 Kalendertage zu Beginn und 3 Werktage danach, SEPA 6 Werktage, erste Auszahlung 7 bis 14 Tage, manuelle Auszahlung 1 bis 4 Werktage), Apple (mindestens 50 % der Prüfungen unter 24 Stunden, 90 % unter 48 Stunden), Google Play (bis 7 Tage; 14 Tage Test bei neuen persönlichen Konten), gesetzliche Fristen (DSGVO ein Monat und 72 Stunden, § 355 BGB, § 14 VVG, § 42 MarkenG, § 18 UStG, SEPA-Rückgabefristen), außerdem sekundär: GmbH-Gründung (4 bis 8 Wochen), Markeneintragung (3 bis 8 Monate), Elektronikprototyp (2 bis 3 Wochen Teilebeschaffung, etwa 1 Woche Fertigung). Beschlüsse und Repo-Regeln (B): Reservierungsdauer 30 Minuten, Git-Arbeitsmodell, Onboarding-Anleitung.')
    a('')
    a(t['daten'])
    a('')
    a('**Neue Annahmen (A-27 bis A-37, im Glossar als „offen/Annahme“ angelegt):** A-27 interner Arbeitsaufwand je Schritt in Stunden; A-28 Teamverfügbarkeit (10 / 7,5 / 5 Stunden je Woche) und Gruppentermin (0 bis 7 Tage); A-29 Reaktions- und Lieferzeiten der Partner (Agentur, Fertiger, Fulfillment, Versicherer, Kanzlei, Steuerberatung, Zahlungs-KYC); A-30 Paketlaufzeiten (Hinweg 1 / 2 / 3, Rückweg 2 / 3 / 5 Werktage); A-31 Zeiten von Behörden, Prüfstellen, Notar und Förderstellen ohne belegte Zahl; A-32 Kundenreaktionszeiten (Anbieter und Fahrer); A-33 Auszahlungsrhythmus (Annahme: monatlich); A-34 Ladedauer (10 / 20 kWh bei 11 kW sowie halbe Leistung, aus A-16 und A-20: 0,9 / 1,8 / 3,6 Stunden); A-35 Entwicklungs-, Fertigungs- und Testzeiten (App, Gadget, Feldtest); A-36 Dauer des Aufbaus der Anbieter-Basis bis zur Mindestzahl (A-06): 60 / 120 / 240 Kalendertage; A-37 SLA-Vorschläge für Partner (05e).')
    a('')
    a('## 4 Ergebnis je Prozess und Variante')
    a('Ideal: Arbeitstage ohne Teamengpass. Realistisch: Kalendertage mit Teamengpass (A-28). Jede Zeile gibt die Szenarien minimal / normal / maximal an. „Engpass“ ist der Schritt mit dem größten Beitrag auf dem kritischen Pfad (normal, realistisch).')
    a('')
    a(t['ergebnis'])
    a('')
    a('![Durchlaufzeiten je Prozess](../praesentation/grafiken/prozess-durchlaufzeiten.png)')
    a('')
    a('*Logarithmische Zeitachse. Balken = realistisch, normal; Linie = minimal bis maximal; Raute = ideal (normal). Es ist je Prozess die erste Variante gezeigt.*')
    a('')
    a('## 5 Streckung durch die Teamzeit (Sensitivität)')
    a('Wie ändert sich die realistische Durchlaufzeit (normal), wenn die Teamverfügbarkeit je Person von 5 auf 40 Stunden je Woche steigt? Externe Schritte und Fristen bleiben gleich.')
    a('')
    a('| Prozess | 5 h/Woche | 7,5 h/Woche (Basis) | 10 h/Woche | 20 h/Woche | 40 h/Woche (Vollzeit) |')
    a('|---|---|---|---|---|---|')
    for r in sens_rows():
        a(r)
    a('')
    a('**Lesart:** Wo Prozesse überwiegend aus internen Schritten bestehen (Support, Monatsplanung, Dokumentenänderung), verkürzt zusätzliche Teamzeit die Durchlaufzeit stark; bei Prozessen mit Partner- und Behördenzeiten (Gadget, Gründung) kaum. **Folge:** Zusätzliche Kapazität lohnt sich zuerst im Support und in der Finanzsteuerung, nicht in der Hardwareentwicklung, deren Zeit an Partnern und Zulassungen hängt.')
    a('')
    a('## 6 Prüfung gegen gesetzliche und vertragliche Fristen')
    a('Gesetzliche Fristen sind Obergrenzen. Verglichen werden die Durchlaufzeiten (minimal / normal / maximal) mit der Frist.')
    a('')
    a('| Vorgang | Frist (Quelle) | Durchlaufzeit realistisch (min / normal / max) | Frist in Tagen | Ergebnis |')
    a('|---|---|---|---|---|')
    for r in frist_rows():
        a(r)
    a('')
    a('**Folge für die Planung:** Die Voranmeldung muss vor Monatsende vorbereitet werden (Belege laufend sammeln, Daten schon am Monatsletzten an die Steuerberatung geben); die Dauerfristverlängerung ist im Gesetzestext nur als Verordnungsermächtigung angelegt (Q-13) und wird mit der Steuerberatung geklärt. Alle Fristen zur Datenpanne und Auskunft sind erreichbar, **wenn** Bereitschaft (A-28) und Zuarbeit der Auftragsverarbeiter (Q-14) vertraglich gesichert sind.')
    a('')
    a('## 7 Programm-Netzplan: Dauer bis zum Pilotstart')
    a('Das Aufbaujahr verknüpft die Prozesse des Aufbaus zu einem Netzplan. Die Dauern stammen aus den Prozessberechnungen (Abschnitt 4); Teilprozesse werden an der Stelle geteilt, an der eine Voraussetzung (Gründung, Partnerwahl) eintreten muss. **Annahme:** Verträge mit Partnern werden erst nach der Eintragung der Gesellschaft unterzeichnet (Q-12: Die Gesellschaft entsteht erst mit der Eintragung; wer vorher handelt, haftet persönlich). Anbieter werden vor dem ersten Gadget gewonnen (Warteliste, A-36); die Aktivierung der Mindestzahl erfolgt parallel (K2).')
    a('')
    a(t['programm'])
    a('')
    a('| Szenario | Ideal in Arbeitstagen | Realistisch in Kalendertagen | Pilotstart bei Aufbaubeginn %s |' % START.strftime('%d.%m.%Y'))
    a('|---|---|---|---|')
    for i, nm in enumerate(['Minimal', 'Normal', 'Maximal']):
        a('| %s | %s | %s | %s |' % (nm, fmt(pr_i[i]), fmt(pr_r[i]), mon(d(pr_r[i]))))
    a('')
    a('![Programm-Netzplan bis zum Pilotstart](../praesentation/grafiken/prozess-netzplan.png)')
    a('')
    cp = [n for n in PROGRAMM if n[0] in path_n]
    a('**Kritischer Pfad (normal):** %s.' % ' → '.join(path_n))
    a('')
    for n in cp:
        cs = crit_steps(n)
        if cs:
            a('Kritischer Weg in **%s** (%s):' % (n[0], n[1]))
            a('')
            a('| Schritt | Beitrag zur Durchlaufzeit (realistisch, normal) |')
            a('|---|---|')
            for sid, nm, dd in cs:
                a('| %s %s | %s |' % (sid, nm, fmt(dd)))
            a('')
    a('**Aussagen und Hebel (Vorschläge):**')
    a('- **Gate N-2 sofort starten:** Die Eichamt-Auskunft (Schritt K14.2, Annahme 10 / 30 / 60 Arbeitstage) und die Rechtsprüfung stehen am Anfang des kritischen Pfades. Jede Woche Verzug verschiebt den Pilotstart um eine Woche.')
    a('- **Partnersondierung vor dem Konzeptbeschluss beginnen:** Die Auswahl des Entwicklungs- und Fertigungspartners (M5 Hardware) steht im Modell hinter der Entscheidung Option A oder B und trägt rund 96 Tage bei; Marktsondierung und Angebotsanfragen (M5 Schritte 1 bis 5) können vorher laufen und verkürzen den kritischen Pfad um bis zu diesen Wert (Obergrenze, nicht berechnet).')
    a('- **Zulassung und Entwicklung überlappen lassen:** CE- und Eichrechtsprüfung nach dem Labortest anstoßen, nicht erst nach dem Feldtest (im Modell nach dem Labortest, parallel zum Feldtest).')
    a('- **Prototyp früh bestellen:** Bauteilbeschaffung ist laut Foren-Erfahrung (S-03) der größte Zeitfaktor; Bestellung der Teile schon in der Entwicklungsphase.')
    a('- **Option B** (Zähler im Stromkreis) verlängert den Weg (mehr Hardware, Elektriker); Option A bleibt der Plan für den Pilot (Beschluss).')
    a('- **Pilotstart vor Erstserie nur mit Mustern:** Ein Pilot mit wenigen handgefertigten Mustern erlaubt Feldtest und Pilot gleichzeitig; das ist eine Entscheidung der Gruppe und hängt von der Zulassungsfrage ab (Gate N-2, N-3).')
    a('')
    a('## 8 Richtwerte für Zieldurchlaufzeiten')
    a('Aus den Ergebnissen lassen sich **Zielwerte** (realistisch, normal) und **Eskalationsschwellen** (realistisch, maximal) für Qualitätskennzahlen ableiten. Sie sind Vorschläge für M3 und die SLA in 05e; die Gruppe legt sie fest.')
    a('')
    a('| Prozess | Variante | Zielwert (normal) | Eskalationsschwelle (maximal) |')
    a('|---|---|---|---|')
    for pid in ['K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7', 'K8', 'K9', 'K10', 'K11', 'K13', 'K15', 'U5', 'U7', 'U8']:
        p = PROC[pid]
        for v in p.variants:
            ideal, real, path = results(pid, v)
            a('| %s %s | %s | %s | %s |' % (pid, p.name.split(' (')[0], v, fmt(real[1]), fmt(real[2])))
    a('')
    a('## 9 Offene Punkte und nächste Schritte')
    a('1. **Angebote einholen**, damit Annahmen durch Werte ersetzt werden: Gadget-Entwicklung und Fertigung (Jannik), App-Agentur (Damian), Fulfillment und Paketdienst (Jannik), Zahlungsdienstleister (Ben), Versicherer (Ben), Kanzlei (Ben).')
    a('2. **Gate N-2:** schriftliche Auskunft des Eichamts mit Bearbeitungsdauer; **Prüfstellen für Eichrecht und CE** nach Dauer und Kosten anfragen. Damit entfällt die größte Unsicherheit im Programm.')
    a('3. **Zahlungsdienstleister wählen** und Auszahlungsrhythmus festlegen (A-33): wöchentlich statt monatlich würde die Wartezeit für Anbieter um etwa die Hälfte senken (Rechenwert: Wartezeit bis zum Termin 0 bis 7 statt 0 bis 31 Tage).')
    a('4. **Teamzeit klären:** Welche Rollen können im Pilot mehr als 5 bis 10 Stunden je Woche leisten (Abschnitt 5)? Supportzeit und Bereitschaft festlegen (K7, U7).')
    a('5. **Pilotdaten:** Nach dem Pilot jeden Prozess messen und die Annahmen A-27 bis A-36 durch Messwerte ersetzen; danach Monte-Carlo-Simulation prüfen.')
    a('6. **Pilotstart 2027:** Entscheidung der Gruppe zum Zeitziel (Beschluss I.2), da Abschnitt 7 den Termin als gefährdet zeigt; Optionen: Pilot mit Mustern, Zulassung parallel, späterer Termin.')
    a('7. **Prüfung der Quellen:** Stripe-Seite wurde nur bis Zeichen 100.000 von 140.578 gelesen; Google-Play-Testpflicht (14 Tage) gilt laut Seite für persönliche Konten, Geltung für Unternehmenskonten klären.')
    open(os.path.join(ROOT, 'kapitel/05d-durchlaufzeiten.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')


# ================================================================== 05e
def sla_table():
    ps = partner_steps()
    L = ['| Partner | Prozess | Leistung (Schritt) | Art | Ziel normal | Obergrenze max | Quelle |', '|---|---|---|---|---|---|---|']
    for g, plist in GROUPS:
        for pn in plist:
            for p, st in ps.get(pn, []):
                t = st.times if not isinstance(st.times, dict) else st.times.get(p.variants[0], st.times.get('*'))
                if t is None:
                    continue
                unit = 'AT' if st.kind == 'e' else 'KT'
                L.append('| %s | %s | %s %s | %s | %s %s | %s %s | %s |' % (pn, p.id, st.id, st.name, 'extern' if st.kind == 'e' else 'Frist/Wartezeit', dec(t[1], 1), unit, dec(t[2], 1), unit, st.src))
    return '\n'.join(L)


def matrix():
    ps = partner_steps()
    pids = [p.id for p in P]
    allowed = {pn for _, pl in GROUPS for pn in pl}
    cols = [x for x in pids if any(p.id == x for pn, lst in ps.items() if pn in allowed for p, _ in lst)]
    L = ['| Partner | ' + ' | '.join(cols) + ' |', '|---|' + '---|' * len(cols)]
    for g, plist in GROUPS:
        for pn in plist:
            ids = {p.id for p, _ in ps.get(pn, [])}
            L.append('| %s | ' % pn + ' | '.join('●' if c in ids else '' for c in cols) + ' |')
    return '\n'.join(L), cols


def write_05e():
    ps = partner_steps()
    mt, cols = matrix()
    m5 = {v: results('M5', v)[1] for v in PROC['M5'].variants}
    m6 = {v: results('M6', v)[1] for v in PROC['M6'].variants}
    m7 = {v: results('M7', v)[1] for v in PROC['M7'].variants}
    L = []
    a = L.append
    a('# 5e Qualitätssicherung und Einbindung der Partner in unsere Prozesse (Entwurf)')
    a('')
    a('Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-13 (`ABGABENPLAN.md`) · Verantwortlich: Ben')
    a('')
    a('Grundlage: `kapitel/05c-prozesse.md` (alle Prozesse), `kapitel/05d-durchlaufzeiten.md` (Zeiten, Fristen), `kapitel/05a-ressourcen.md`, `kapitel/05b-rollen-kompetenzbereiche.md`, `kapitel/07a-kostenstruktur.md`, `Produktpolitik/Produktpolitik.md`, `recherche/durchlaufzeiten-quellen.md`. Ausgangsfrage: **Wie kann unsere Qualität dauerhaft gesichert werden, und wie werden unsere Partner in unser Ökosystem (unsere Prozesse) eingebaut?** Beantwortet wird sie **auf der Grundlage der vollständig dokumentierten Prozesse** (05c); ohne beschriebene Prozesse lässt sich weder Qualität messen noch ein Partner einbinden. Die Tabellen zu Partnern und SLA werden aus dem Prozessmodell erzeugt.')
    a('')
    a('## 1 Antwort in Kürze')
    a('Qualität wird **nicht am Ende geprüft, sondern als Regelkreis betrieben** (Anlehnung an ISO 9001, Abschnitt 3):')
    a('1. **Jeder Prozess ist beschrieben** (05c): Ziel, Auslöser, Ergebnis, Verantwortlicher, Schritte, Partner, Schnittstellen. Änderungen laufen nur über Pull Request mit Review (U9).')
    a('2. **Jeder Prozess hat Kennzahl und Zielwert** (05c Steckbrief, 05d Abschnitt 8). Gemessen wird aus der Plattform automatisch und aus den Berichten der Partner.')
    a('3. **Ein fester Prüftakt** schließt den Regelkreis (Abschnitt 4): täglich Support-Queue, wöchentlich Kennzahlen, monatlich Qualitätsreview (M3), quartalsweise Partner-Review (M6) und Risikoreview (M4), jährlich Audit.')
    a('4. **Abweichung → Ursache → Maßnahme → Wirksamkeitsprüfung** (M3, Schritte 4 bis 9); Wiederholfehler lösen eine Prozessänderung aus.')
    a('5. **Partner sind in denselben Regelkreis eingebaut** (Abschnitt 5): feste Mindeststandards (P-1 bis P-15), SLA mit Werten aus den Prozessen, definierte Schnittstelle, Berichtspflicht, Auditrecht, Eskalationsweg und Exit-Plan (M5 bis M7). Ein Partner ist erst produktiv, wenn er alle Punkte der Einbindungs-Checkliste (5.6) erfüllt.')
    a('6. **Kritische Funktionen sind doppelt abgesichert** (Zahlung, Fertigung, Hosting): Exit-Plan ab Beginn, Zweitpartner ab Skalierung.')
    a('')
    a('## 2 Qualitätsziele und Kennzahlen (Vorschlag)')
    a('Die Ziele leiten sich aus dem Nutzenversprechen ab (Beschluss I.3: planbar, nah, verfügbar; rundum sorglos). Zielwerte aus Zeitmessung stammen aus 05d; andere Zielwerte stehen als **Annahme** bereit und werden im Pilot gemessen (kein Wert ohne Messung).')
    a('')
    a('| Nr. | Qualitätsziel | Kennzahl | Prozess | Zielwert |')
    a('|---|---|---|---|---|')
    for r in [
        ('Q1', 'Verlässliche Reservierung', 'Anteil erfolgreicher Reservierungen', 'K4', 'im Pilot messen, Zielwert als Annahme festlegen'),
        ('Q2', 'Korrekte Abrechnung', 'Abrechnungsfehler je 1.000 Vorgänge', 'K6', 'Zielwert festlegen (Eichrecht-Datenkette)'),
        ('Q3', 'Sicherheit der Nutzer und der Wallbox', 'Schäden je 1.000 Ladevorgänge; Erstantwort im Notfall', 'K8, K7', 'Erstantwort Notfall ≤ %s (05d)' % fmt(total('K7', 'Notfall (Sicherheit, Wallbox blockiert)', 1, 'real')[1]['3n'])),
        ('Q4', 'Schneller Support', 'Zeit bis Erstantwort; Lösungszeit', 'K7', 'Erstantwort Standardanfrage ≤ %s; Lösung ≤ %s' % (fmt(total('K7', 'Standardanfrage', 1, 'real')[1]['3']), fmt(results('K7', 'Standardanfrage')[1][1]))),
        ('Q5', 'Gadget-Qualität', 'Defektquote; Rückgabequote; Zeit ohne Gadget', 'K11, K10', 'Zeit ohne Gadget (Vorab-Austausch) ≤ %s (05d); Quoten im Pilot messen' % fmt(results('K11', 'Vorab-Austausch')[1][1])),
        ('Q6', 'Rechtssichere Abläufe', 'Fristen eingehalten (Datenschutz, Steuern)', 'U7, U5', '100 % (siehe 05d Abschnitt 6)'),
        ('Q7', 'Zuverlässige Auszahlung', 'Auszahlung am vereinbarten Termin', 'K6', '100 %%; Wartezeit Ladeende bis Gutschrift ≤ %s (Karte, 05d)' % fmt(results('K6', 'Karte')[1][1])),
        ('Q8', 'Verlässliche Partner', 'SLA-Erfüllung je Partner (Scorecard)', 'M6', '≥ vereinbarte Quote, Zielwert als Annahme A-37'),
        ('Q9', 'Lernende Organisation', 'Anteil Maßnahmen mit Wirksamkeitsnachweis; Wiederholfehler', 'M3', 'Zielwert festlegen; Wiederholfehler fallend'),
    ]:
        a('| %s | %s | %s | %s | %s |' % r)
    a('')
    a('## 3 Anlehnung an ISO 9001')
    a('Die Gliederung folgt den Kapiteln der Norm (bekannte Struktur 4 bis 10; die Norm wurde **nicht im Volltext** geprüft). Es handelt sich um eine **Anlehnung, keine Zertifizierung**; ein Zertifikat ist nach dem Pilot zu prüfen (Kosten und Nutzen offen).')
    a('')
    a('| ISO-Kapitel | Anforderung in Kürze | Umsetzung bei uns | Prozess / Datei |')
    a('|---|---|---|---|')
    for r in [
        ('4 Kontext der Organisation', 'Kontext, interessierte Parteien, Anwendungsbereich', 'Zielmarkt, Kunden (Fahrer, Anbieter), Wettbewerb, Partner, Behörden; Prozesslandkarte als Anwendungsbereich', '03b, 03c, 01a, 05c; M1, M4'),
        ('5 Führung', 'Verantwortung, Qualitätspolitik, Rollen', 'Qualitätsziele Q1 bis Q9, Rollen R1 bis R6 mit Vertretung, Beschlüsse mit Datum', '05b, 00d; M1'),
        ('6 Planung', 'Risiken und Chancen, Qualitätsziele, Änderungsplanung', 'Risikoliste, Qualitätsziele je Prozess, Kapazitätsplanung nach Teamzeit (A-05)', 'M4, M2; 07a'),
        ('7 Unterstützung', 'Ressourcen, Kompetenz, Bewusstsein, Kommunikation, dokumentierte Information', 'Teamzeit und Budget, Vertretungen, Onboarding, Git als Dokumentenlenkung (Versionen, Review), Partnerliste', '05a, 05b; U9, M5'),
        ('8 Betrieb', 'Planung und Steuerung der Prozesse, Anforderungen, Beschaffung externer Leistungen, Freigaben', 'Kernprozesse K1 bis K16, Gate-Freigaben (Eichrecht, Recht, Nachfrage), Partnerauswahl nach Kriterien, Wareneingangsprüfung', 'K-Prozesse, M5, K14, K15'),
        ('9 Bewertung der Leistung', 'Überwachung, Messung, Analyse, internes Audit, Managementbewertung', 'Prozesskennzahlen, Partner-Scorecard, Jahresaudit, monatliches und quartalsweises Review', 'M3, M6'),
        ('10 Verbesserung', 'Nichtkonformität, Korrekturmaßnahmen, ständige Verbesserung', 'Ursachenanalyse, Maßnahmenliste mit Wirksamkeitsprüfung, Lessons Learned nach Störungen', 'M3, K7, K8, K9, M7'),
    ]:
        a('| %s | %s | %s | %s |' % r)
    a('')
    a('## 4 Regelkreis (PDCA) und Prüftakt')
    a('| Takt | Was wird geprüft | Wer | Prozess | Ergebnis |')
    a('|---|---|---|---|---|')
    for r in [
        ('täglich', 'offene Tickets, Notfälle, Plattformstatus, Zahlungsausfälle', 'R3 (Support), R1 (Technik)', 'K7, U8', 'Tickets bearbeitet, Störungen gemeldet'),
        ('wöchentlich', 'Trichterzahlen (Anbieter, Fahrer), Aktivitätsquote, Reklamationen, Lieferstand Gadgets', 'R3, R2', 'K1, K2, K15', 'Kanalentscheidung, Nachbestellung'),
        ('monatlich', 'Qualitätskennzahlen aller Prozesse, Abrechnung und Auszahlung, Finanzen', 'R6 (M3), R5 (M2)', 'M3, M2, K6, U5', 'Maßnahmenliste, Abweichungsbericht'),
        ('quartalsweise', 'Partner-Scorecards, Risiken und Rechtsänderungen, Strategie und Annahmen', 'R6, Gruppe', 'M6, M4, M1', 'Partnermaßnahmen, Risikoliste, Beschlüsse'),
        ('jährlich', 'Partner-Audit vor Ort, Notfallübung (Partnerausfall, Datenpanne), Qualitätspolitik, Prozessdokumentation', 'R6, R1, Gruppe', 'M6, M7, U7, M1', 'Auditbericht, aktualisierte Dokumentation'),
        ('ereignisbezogen', 'Schaden, Datenpanne, Rechtsänderung, Partnerausfall, Wiederholfehler', 'je nach Prozess', 'K8, U7, M4, M7, M3', 'Sofortmaßnahme, Ursachenanalyse'),
    ]:
        a('| %s | %s | %s | %s | %s |' % r)
    a('')
    a('**Eskalationsstufen** (Vorschlag; Zeiten aus 05d):')
    a('')
    a('| Stufe | Auslöser | Verantwortlich | Frist |')
    a('|---|---|---|---|')
    a('| 1 | Abweichung im Prozess (Ticket, SLA-Wert überschritten) | Prozessverantwortliche Person | bis zur Eskalationsschwelle des Prozesses (05d Abschnitt 8) |')
    a('| 2 | Schwelle überschritten oder Wiederholfehler | R6 (M3) | beim nächsten Monatsreview, bei Sicherheit sofort |')
    a('| 3 | Partner verletzt SLA mehrfach oder Sicherheitsfall | Gruppe (M6: Eskalation, Termin höchstens 7 Tage) | binnen einer Woche nach Feststellung |')
    a('| 4 | Rechtsrisiko, Datenpanne, Vertragsbruch | R6 mit Kanzlei | Meldefristen beachten (Datenpanne 72 Stunden, Q-06) |')
    a('')
    a('## 5 Einbindung der Partner in unser Ökosystem')
    a('### 5.1 Ökosystem')
    a('![Ökosystem der Partner](../praesentation/grafiken/prozess-oekosystem.png)')
    a('')
    a('*Die Plattform (App, Marktplatzlogik, Daten, Marke, Akquise, Steuerung) bleibt im Eigenbesitz; Partner liefern Entwicklung, Fertigung, Zahlung, Logistik, Versicherung, Vertrieb und Beratung (Make-or-Buy, `07a` Abschnitt 6). Die Kürzel an den Partnern nennen die Prozesse, in denen sie mitwirken.*')
    a('')
    a('### 5.2 Partner-Lebenszyklus')
    a('Jeder Partner durchläuft dieselben Phasen; sie sind als Prozesse beschrieben (05c):')
    a('')
    a('| Phase | Prozess | Inhalt | Durchlaufzeit realistisch (min / normal / max) |')
    a('|---|---|---|---|')
    for v, vals in m5.items():
        a('| Auswahl, Vertrag, Onboarding: %s | M5 | Bedarf, Angebote, Scorecard, Due Diligence, Vertrag und SLA, Schnittstelle, Testlauf, Freigabe | %s |' % (v, fmtr(*vals)))
    for v, vals in m6.items():
        a('| Betrieb: %s | M6 | Leistungsdaten, Scorecard, Gespräch, Maßnahmen, ggf. Eskalation oder Audit | %s |' % (v, fmtr(*vals)))
    for v, vals in m7.items():
        a('| Wechsel: %s | M7 | Exit-Plan, Ersatz, Migration, Löschbestätigung | %s |' % (v, fmtr(*vals)))
    a('')
    a('### 5.3 Feste Partner-Standards (Mindestanforderungen)')
    a('Diese Standards gelten für **jeden** Partner und werden im Vertrag verankert (M5 Schritt 6 und 7) und im Betrieb geprüft (M6). Wo ein Standard nicht zutrifft (z. B. keine personenbezogenen Daten), wird das im Vertrag vermerkt. Beträge, Quoten und Zeiten sind **Vorschläge (Annahme A-37)**.')
    a('')
    a('| Nr. | Standard | Begründung / Quelle | Nachweis | Prüfung |')
    a('|---|---|---|---|---|')
    for r in [
        ('P-1', 'Schriftlicher Vertrag mit Leistungsbeschreibung, SLA, Kontakt- und Eskalationsweg, Laufzeit und Kündigung', 'Verbindlichkeit; Eskalation in M6', 'unterzeichneter Vertrag', 'M5 Schritt 9; jährlich'),
        ('P-2', 'Auftragsverarbeitungsvertrag nach Art. 28 DSGVO bei personenbezogenen Daten: Weisungsbindung, Vertraulichkeit, Sicherheitsmaßnahmen, Unterstützung bei Betroffenenrechten und Meldepflichten, Löschung oder Rückgabe, Audits', 'Q-14', 'Vertrag, Maßnahmenbeschreibung', 'M5 Schritt 6; M6 Audit'),
        ('P-3', 'Datenhaltung in der EU', 'Beschluss E-4 (`05a`)', 'Vertragsklausel, Standortnachweis', 'M5 Schritt 6'),
        ('P-4', 'Unterauftragnehmer nur mit vorheriger Genehmigung; gleiche Pflichten weitergegeben', 'Q-14 (Art. 28 Abs. 2 und 4)', 'Liste der Unterauftragnehmer', 'M6 quartalsweise'),
        ('P-5', 'Messbare Reaktions- und Lieferzeiten (SLA) mit den Werten aus dem Anhang (Abschnitt 8)', '05d; Annahmen A-29 bis A-31, A-35', 'SLA-Anlage', 'M5 Schritt 11 (Testlauf), M6'),
        ('P-6', 'Regelmäßiger Bericht (Monat oder Quartal) mit den vereinbarten Kennzahlen', 'Grundlage der Scorecard', 'Bericht', 'M6 Schritt 1'),
        ('P-7', 'Auditrecht: Einsicht und Vor-Ort-Prüfung mit angemessener Ankündigung', 'Q-14 (Art. 28 Abs. 3 h)', 'Vertragsklausel', 'M6 Jahresaudit'),
        ('P-8', 'Proaktive Meldung von Abweichungen und Sicherheitsvorfällen: **Datenpannen unverzüglich, spätestens binnen 24 Stunden**, damit unsere 72-Stunden-Frist haltbar bleibt', 'Q-06; 24 Stunden ist Vorschlag (A-37)', 'Notfallkontakt, Meldeprozess', 'M6; U7'),
        ('P-9', 'Rechte an Quellcode, Dokumentation und Daten bei uns oder Herausgabe auf Verlangen', 'Eigenbesitz der Kernlogik (Beschluss I.5); Exit', 'Vertragsklausel, Hinterlegung', 'M5 Schritt 6; M7'),
        ('P-10', 'Exit-Klausel: Kündigungsfrist, Datenübergabe in vereinbartem Format, Übergangsunterstützung, **Löschbestätigung**', 'Q-14 (Löschung oder Rückgabe); M7', 'Exit-Plan als Anlage', 'M7 Schritt 2, 8'),
        ('P-11', 'Haftung und Versicherung: Mindestdeckung durch den Partner (Betrag offen)', 'Haftungsfragen (Z-11, Z-12)', 'Versicherungsnachweis', 'M5 Schritt 6'),
        ('P-12', 'Geheimhaltung (NDA) und Wettbewerbsregeln', '`05a` Abschnitt 2', 'Vertrag', 'M5 Schritt 7'),
        ('P-13', 'Zulassungen und Lizenzen nachweisen (Eichrecht, CE, Zahlungslizenz, Registrierung)', '`05a` Abschnitt 3a, Z-1 bis Z-4', 'Zertifikate, Bescheinigungen', 'M5 Schritt 6; M6'),
        ('P-14', 'Dokumentierte Schnittstelle mit Versionierung; Änderungen mindestens 30 Tage vorher angekündigt (Vorschlag)', 'Schnittstellen zu Zahlung, Fulfillment, Hersteller; Stabilität', 'Schnittstellenbeschreibung', 'M5 Schritt 10; M6'),
        ('P-15', 'Ersatzpartner für kritische Funktionen (Zahlung, Fertigung, Hosting) ab Skalierung; vorher Exit-Plan', 'Abhängigkeit vermeiden', 'Partnerliste mit Ersatz', 'M7; M4'),
    ]:
        a('| %s | %s | %s | %s | %s |' % r)
    a('')
    a('### 5.4 Einbau je Partnergruppe')
    a('Die Tabelle zeigt, **wo** der Partner in unseren Prozessen steht, **wie** er angebunden wird und **woran** wir seine Qualität messen. Zeitwerte nennt der Anhang (Abschnitt 8).')
    a('')
    a('| Partner | Rolle in unseren Prozessen | Anbindung (Schnittstelle) | Qualitätsmessung | Eskalation und Ersatz |')
    a('|---|---|---|---|---|')
    for r in [
        ('Agentur und Hosting', 'App-Entwicklung, Release, Betrieb, Updates (K13, K12, U8)', 'Ticketsystem und Repository (Quellcode bei uns), Staging, Monitoring-Zugang', 'Termintreue je Sprint, Fehler nach Release, Hotfix-Zeit, Verfügbarkeit', 'R1; Exit-Plan mit Quellcode-Herausgabe; Zweitagentur prüfen'),
        ('Entwicklungsdienstleister Gadget', 'Design, Firmware, Messlogik, Labortest (K14)', 'Lastenheft T-1 bis T-9, Review-Termine, Dokumentation', 'Einhaltung Meilensteine, Testprotokolle, Zulassungsfähigkeit', 'R2; Rechte an Design und Firmware bei uns'),
        ('Fertiger', 'Prototyp, Erstserie, Nachbestellung, Garantiefall (K14, K15, K11)', 'Bestell- und Prüfprozess, Wareneingangsprüfung, Chargennummern', 'Lieferzeit, Fehlerquote je Lieferung, Garantie-Reaktion', 'R2; Mindestabnahme verhandeln; zweiter Fertiger ab Skalierung'),
        ('Prüfstellen und Eichbehörde', 'Eichrechtliche Bewertung, CE (K14, U4)', 'Prüfplan, Musterübergabe, schriftliche Bescheinigung', 'Bescheinigung vor Serie (100 %)', 'R2; Gate N-2; keine Versandfreigabe ohne Zulassung'),
        ('App-Stores', 'Veröffentlichung (K13)', 'Store-Konten, Release-Prozess', 'Ablehnungsquote, Prüfzeit', 'R1; Hotfix-Weg'),
        ('Zahlungsdienstleister', 'KYC, Einzug, Settlement, Auszahlung, Pfand, Erstattung (K2, K3, K5, K6, K9, K10)', 'API (Connect-Modell), Webhooks, Auszahlungsplan, Berichte für Buchhaltung', 'Auszahlung am Termin, Ausfallquote, Abgleich Buchhaltung ohne Differenz, Erstattungszeit', 'R5/R6; Ausfall → Zweitanbieter ab Skalierung; Lizenzfrage (Z-3) im Vertrag'),
        ('Fulfillment', 'Lager, Kommissionierung, Wareneingang, Rückgabeprüfung (K2, K10, K11, K15)', 'Bestell-API oder Datei, Statusmeldungen, Prüfprotokoll', 'Zeit bis Versand, Fehlversand, Prüfdauer bei Rückgabe, Bestandsgenauigkeit', 'R2; Bestandsabgleich monatlich; Ersatzlager'),
        ('Paketdienst', 'Hin- und Rücktransport (K2, K10, K11)', 'Labelerzeugung, Sendungsverfolgung', 'Laufzeit, Verlustquote', 'R2; Mehrere Dienste möglich'),
        ('Versicherer', 'Police, Schadenprüfung und Regulierung (K8)', 'Schadenmeldeformular, Portal, Ansprechperson', 'Zeit Meldung bis Entscheidung (Obergrenze ein Monat, Q-09), Ablehnungsquote', 'R6; Rahmenvertrag; Wechsel nur zum Policenende'),
        ('Wallbox-Hersteller', 'Schnittstelle, Freischaltung, Dokumentation (K2, K12)', 'OCPP/Modbus/MQTT/HTTP, Anfrageweg', 'Antwortzeit, Stabilität der Schnittstelle', 'R1; Kompatibilitätsliste, Fallback offene Schnittstellen'),
        ('Elektriker und Installateure', 'Einbau bei Option B, Empfehlung, Installationsservice (K2, K1)', 'Terminportal oder E-Mail, Checkliste, Foto-Dokumentation', 'Termintreue, Fehlerquote bei Einbau, Kundenzufriedenheit', 'R2/R3; Rahmenvertrag, Qualifikationsnachweis'),
        ('Vertriebspartner (PV-Installateure, Stadtwerke, Hausverwaltungen)', 'Kontaktübergabe und Empfehlung (K1, K16)', 'Übergabeformular mit Einwilligung, Material', 'Konversion je Partner, Kosten je aktivem Anbieter (A-24)', 'R3; Vergütung im Vertrag; Datenschutz bei Kontaktdaten'),
        ('Kanzlei', 'Rechtsprüfung, Verträge, Marke, Eichrecht (M4, M5, U1 bis U4, U10, K14)', 'Auftragsportal oder E-Mail, Fristenliste', 'Antwortzeit, Verwertbarkeit der Auskunft, Kosten je Auftrag', 'R6; Zweitmeinung bei Risiko'),
        ('Steuerberatung', 'Buchhaltung, Voranmeldung, Jahresabschluss (U5)', 'Beleg- und Datenübergabe monatlich, Datev-Export o. Ä. (offen)', 'Fristeinhaltung (10. Tag, Q-13), Fehler je Voranmeldung', 'R5; Vertretung R6'),
        ('Auftragsverarbeiter (Datenschutz)', 'Auskunft, Löschung, Datenpanne (U7)', 'AVV, Meldekette, Notfallkontakt 24/7 (Vorschlag)', 'Zuarbeit innerhalb 3 bis 7 Arbeitstage (Annahme), Meldung binnen 24 Stunden', 'R6; Audit'),
        ('Notar, Bank und Ämter', 'Gründung, Registrierung, Gewerbe (U1, U4)', 'Termin, Formulare', 'Fristen und Vollständigkeit', 'R6; einmalige Leistungen'),
        ('Förderstellen, Hochschule, Investoren', 'Finanzierung (U6)', 'Antrag, Gespräch', 'Bearbeitungsdauer, Auflagen erfüllt', 'R5; Reihenfolge nach Beschluss E-6'),
    ]:
        a('| %s | %s | %s | %s | %s |' % r)
    a('')
    a('### 5.5 Partner-Prozess-Matrix (aus dem Prozessmodell)')
    a('● = Partner wirkt in diesem Prozess mit (externer Schritt oder Frist). M5 und M6 gelten für alle Partner.')
    a('')
    a(mt)
    a('')
    a('### 5.6 Einbindungs-Checkliste (Gate vor dem Produktivbetrieb)')
    a('Ein Partner geht erst in den Produktivbetrieb (M5 Schritt 12), wenn **alle** Punkte erfüllt sind:')
    a('')
    a('| Nr. | Prüfpunkt | Nachweis | Verantwortlich |')
    a('|---|---|---|---|')
    for r in [
        ('1', 'Vertrag mit SLA, Eskalationsweg und Exit-Klausel unterzeichnet (P-1, P-10)', 'Vertrag', 'R6'),
        ('2', 'AVV und Datenstandort EU geprüft, Unterauftragnehmer bekannt (P-2 bis P-4)', 'AVV, Liste', 'R6'),
        ('3', 'Zugänge und Rollen eingerichtet (Prinzip der geringsten Rechte), Notfallkontakt hinterlegt', 'Zugangsliste', 'R1/R2'),
        ('4', 'Schnittstelle beschrieben und getestet (P-14)', 'Testprotokoll', 'R1/R2'),
        ('5', 'Testlauf im Echtbetrieb: SLA-Werte gemessen und erreicht (M5 Schritt 11)', 'Messwerte', 'Fachrolle'),
        ('6', 'Zulassungen und Lizenzen vorgelegt (P-13)', 'Zertifikate', 'R6'),
        ('7', 'Exit-Plan und Ersatzpartner (bzw. Begründung) dokumentiert (P-10, P-15)', 'Anlage', 'R6'),
        ('8', 'Eintrag in die Partnerliste, Scorecard angelegt, nächstes Review terminiert (M6)', 'Partnerliste', 'R6'),
    ]:
        a('| %s | %s | %s | %s |' % r)
    a('')
    a('### 5.7 Partner-Scorecard (Vorschlag)')
    a('Die Scorecard bewertet jeden Partner quartalsweise (M6). Dimensionen, Gewichte und Ampelgrenzen sind **Vorschläge (Annahme A-37)**; die Gruppe legt sie fest.')
    a('')
    a('| Dimension | Beispielkennzahlen | Gewicht (Vorschlag) |')
    a('|---|---|---|')
    a('| Qualität | Fehlerquote, Nacharbeit, Ablehnungen, Zufriedenheit der Nutzer | 35 % |')
    a('| Termin | SLA-Einhaltung, Lieferzeit, Reaktionszeit | 25 % |')
    a('| Compliance | Zulassungen, Datenschutz, Meldungen, Audit | 20 % |')
    a('| Kommunikation | Erreichbarkeit, Berichte, Proaktivität | 10 % |')
    a('| Kosten | Preisstabilität, Abrechnungsfehler | 10 % |')
    a('')
    a('Ampel: grün = Ziel erreicht, gelb = Abweichung mit Maßnahmenplan, rot = SLA verletzt oder Sicherheitsrisiko (→ Stufe 3). Schwellen als Prozentwerte erst nach den ersten zwei Quartalen Daten festlegen.')
    a('')
    a('## 6 Qualität im Lebenszyklus der Prozesse')
    a('| Thema | Regel |')
    a('|---|---|')
    a('| **Dokumentenlenkung** | Prozesse, Zahlen und Annahmen liegen in Git; jede Änderung geht über Pull Request mit Review durch eine andere Person (Gruppenregel, U9); Änderungen an `CLAUDE.md`, `.claude/` und `GIT-ZUSAMMENARBEIT.md` brauchen zusätzlich Freigabe von Ben oder Jannik. Das Prozessmodell (`finanzen/durchlaufzeit_daten.py`) ist die Quelle von 05c bis 05e. |')
    a('| **Änderungsmanagement** | Eine Prozessänderung wird in M3 beschlossen (Maßnahme), in der Datendatei geändert, 05c bis 05e neu erzeugt, im Pull Request geprüft und den Betroffenen (Partner mit Schnittstelle) mitgeteilt. |')
    a('| **Kompetenz und Vertretung** | Jede Rolle hat eine Vertretung (05b); Prozessbeschreibungen sind so geschrieben, dass die Vertretung übernehmen kann; Onboarding neuer Mitglieder (U9). |')
    a('| **Freigaben (Gates)** | Gadget-Versand nur nach Eichrecht und CE; Partner-Produktivbetrieb nur nach Checkliste; App-Release nur nach Vier-Augen-Abnahme (K13 Schritt 6). |')
    a('| **Fehlerkultur** | Fehler und Beinahe-Fehler werden ohne Schuldzuweisung erfasst (Ticket, Lessons Learned); Ziel ist die Ursache, nicht die Person. |')
    a('| **Notfallübung** | Jährlich: Partnerausfall (M7 Notfall) und Datenpanne (U7) als Übung, mit Messung der Reaktionszeit gegen 05d. |')
    a('')
    a('## 7 Qualitätssicherung nach Phasen')
    a('| Phase | Schwerpunkt | Maßnahmen |')
    a('|---|---|---|')
    a('| **Aufbaujahr** | Voraussetzungen und Gates | Prozesse dokumentieren (05c), Partner nach M5 auswählen (SLA, AVV, Exit), Eichrecht und Recht klären, Messpunkte in der Plattform anlegen |')
    a('| **Pilot 2027** | Messen und lernen | Kennzahlen je Prozess erheben, Annahmen A-27 bis A-37 durch Messwerte ersetzen, monatliches M3, quartalsweises M6, erste Notfallübung |')
    a('| **Skalierung 2028 bis 2031** | Dauerhaft absichern | Jahresaudit je kritischem Partner, Zweitpartner für Zahlung, Fertigung und Hosting, eigene Qualitätsrolle, ISO-9001-Zertifizierung prüfen, Support extern oder eigene Stellen |')
    a('')
    a('## 8 Anhang: SLA-Entwurf je Partner (aus den Prozessen)')
    a('Zeiten der Partner- und Behördenschritte (extern in Arbeitstagen AT, Fristen und Wartezeiten in Kalendertagen KT) aus 05c. „Ziel normal“ ist der Zielwert, „Obergrenze“ die Eskalationsschwelle. **Quelle:** Q belegt, S sekundär, A Annahme (A-29 bis A-31, A-35); die Werte sind Verhandlungsgrundlage, nicht zugesagt.')
    a('')
    a(sla_table())
    a('')
    a('## 9 Offene Punkte und nächste Schritte')
    a('1. Gruppe bestätigt Qualitätsziele (Abschnitt 2), Partner-Standards P-1 bis P-15 (5.3), Checkliste (5.6) und Scorecard (5.7).')
    a('2. Konkrete Partner auswählen und Angebote einholen (M5); SLA-Werte aus dem Anhang als Verhandlungsbasis nutzen.')
    a('3. Rechtsprüfung der Vertragsstandards (AVV, Haftung, Exit, Quellcode) durch Kanzlei (U3).')
    a('4. Messpunkte in der Plattform festlegen (R1): Welche Kennzahl kommt aus welchem Ereignis (Reservierung, Start, Ende, Ticket)?')
    a('5. Zielwerte für Quoten festlegen, wenn Pilotdaten vorliegen (Q1, Q2, Q5, Q8, Q9).')
    a('6. ISO-9001-Anlehnung: Norm im Volltext prüfen, bevor eine Konformität behauptet wird; Zertifizierung nach dem Pilot bewerten.')
    open(os.path.join(ROOT, 'kapitel/05e-qualitaetssicherung-partner.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')


# ================================================================== Grafiken
S = 2
BG = (239, 235, 226); CARD = (250, 248, 243); INK = (30, 43, 46); MUTED = (107, 119, 116); HAIR = (207, 200, 186); PAPER = (244, 240, 231)
C_M = (47, 95, 143); C_K = (46, 111, 94); C_U = (185, 129, 31); C_X = (176, 80, 59)
_fc = {}


def F(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + name, int(size * S))
    return _fc[k]


SANS, SANSB, SERIF, SERIFI, MONO = 'InstrumentSans-Regular.ttf', 'InstrumentSans-Bold.ttf', 'InstrumentSerif-Regular.ttf', 'InstrumentSerif-Italic.ttf', 'DMMono-Regular.ttf'


class Cv:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new('RGB', (w * S, h * S), BG)
        self.d = ImageDraw.Draw(self.img)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=0, r=0):
        b = [x0 * S, y0 * S, x1 * S, y1 * S]
        if r:
            self.d.rounded_rectangle(b, radius=r * S, fill=fill, outline=outline, width=int(w * S))
        else:
            self.d.rectangle(b, fill=fill, outline=outline, width=int(w * S))

    def circ(self, cx, cy, r, fill=None, outline=None, w=0):
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill, outline=outline, width=int(w * S))

    def line(self, x0, y0, x1, y1, col, w=2):
        self.d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=col, width=int(w * S))

    def text(self, x, y, s, font, col, anchor='la'):
        self.d.text((x * S, y * S), s, font=font, fill=col, anchor=anchor)

    def tw(self, s, font):
        return self.d.textlength(s, font=font) / S

    def track(self, x, y, s, font, col, sp=4, anchor='l'):
        tot = sum(self.tw(c, font) + sp for c in s) - sp
        if anchor == 'r':
            x -= tot
        if anchor == 'm':
            x -= tot / 2
        for c in s:
            self.text(x, y, c, font, col)
            x += self.tw(c, font) + sp

    def wrap(self, s, font, maxw):
        words, lines, cur = s.split(' '), [], ''
        for w_ in words:
            t = (cur + ' ' + w_).strip()
            if self.tw(t, font) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w_
        lines.append(cur)
        return lines

    def save(self, name):
        out = self.img.resize((self.w, self.h), Image.LANCZOS)
        out.save(os.path.join(GR, name), optimize=True)


def head(cv, kicker, title, sub):
    cv.track(160, 150, kicker, F(MONO, 30), MUTED, 5)
    cv.text(160, 190, title, F(SERIF, 140), INK)
    cv.text(160, 360, sub, F(SANS, 44), MUTED)
    cv.line(160, 430, cv.w - 160, 430, HAIR, 3)


def landkarte():
    W, H = 5600, 3900
    cv = Cv(W, H)
    head(cv, 'PROZESSLANDKARTE  ·  ENTWURF 2026-11-23', 'Führen, Wertschöpfen, Unterstützen', '%d Prozesse in drei Klassen; Kennzahl je Kasten: Varianten · Schritte · Durchlaufzeit (realistisch, normal, erste Variante)' % len(P))

    def box(x, y, w, h, p, col):
        cv.rect(x, y, x + w, y + h, fill=CARD, outline=HAIR, w=2.5)
        cv.rect(x, y, x + 14, y + h, fill=col)
        cv.text(x + 44, y + 22, p.id, F(SERIFI, 78), col)
        nm = p.name
        lines = cv.wrap(nm, F(SANSB, 34), w - 70)
        yy = y + 120
        for ln in lines[:3]:
            cv.text(x + 44, yy, ln, F(SANSB, 34), INK)
            yy += 42
        ideal, real, path = results(p.id, p.variants[0])
        cv.text(x + 44, y + h - 56, '%d Var. · %d Schritte · %s' % (len(p.variants), len(p.steps), fmt(real[1]).split(' (')[0]), F(MONO, 26), MUTED)

    # Führung
    cv.track(160, 480, 'FÜHRUNGSPROZESSE', F(MONO, 32), C_M, 7)
    ms = [p for p in P if p.typ == 'Führung']
    w = (W - 320 - 6 * 40) / 7
    for i, p in enumerate(ms):
        box(160 + i * (w + 40), 540, w, 330, p, C_M)
    # Kern
    cv.track(160, 960, 'KERNPROZESSE  (Wertschöpfung)', F(MONO, 32), C_K, 7)
    cols = [('Anbieter gewinnen', ['K1', 'K12', 'K2']), ('Fahrer laden', ['K3', 'K4', 'K5']), ('Abrechnen', ['K6', 'K9']),
            ('Service und Schaden', ['K7', 'K8']), ('Gadget-Lebenszyklus', ['K14', 'K15', 'K11', 'K10']), ('Produkt und Marke', ['K13', 'K16'])]
    cw = (W - 320 - 5 * 40) / 6
    for i, (nm, ids) in enumerate(cols):
        x = 160 + i * (cw + 40)
        pts = [(x, 1030), (x + cw - 46, 1030), (x + cw, 1090), (x + cw - 46, 1150), (x, 1150), (x + 46, 1090)] if i else [(x, 1030), (x + cw - 46, 1030), (x + cw, 1090), (x + cw - 46, 1150), (x, 1150)]
        cv.d.polygon([(px * S, py * S) for px, py in pts], fill=C_K)
        cv.text(x + (60 if i else 30), 1090, nm, F(SANSB, 36), PAPER, 'lm')
        for j, pid in enumerate(ids):
            box(x, 1190 + j * 330, cw, 306, PROC[pid], C_K)
    # Unterstützung
    cv.track(160, 2560 + 0, '', F(MONO, 32), C_U, 7)
    return cv, W, H


def landkarte_full():
    cv, W, H = landkarte()
    # Unterstützung unterhalb der längsten Kernspalte (4 Boxen: bis 1190+4*330=2510)
    cv.track(160, 2590, 'UNTERSTÜTZUNGSPROZESSE', F(MONO, 32), C_U, 7)
    us = [p for p in P if p.typ == 'Unterstützung']
    w = (W - 320 - 4 * 40) / 5
    for i, p in enumerate(us):
        x = 160 + (i % 5) * (w + 40)
        y = 2650 + (i // 5) * 290
        cv.rect(x, y, x + w, y + 262, fill=CARD, outline=HAIR, w=2.5)
        cv.rect(x, y, x + 14, y + 262, fill=C_U)
        cv.text(x + 44, y + 18, p.id, F(SERIFI, 72), C_U)
        lines = cv.wrap(p.name, F(SANSB, 32), w - 70)
        yy = y + 106
        for ln in lines[:3]:
            cv.text(x + 44, yy, ln, F(SANSB, 32), INK)
            yy += 38
        ideal, real, path = results(p.id, p.variants[0])
        cv.text(x + 44, y + 262 - 46, '%d Var. · %d Schritte · %s' % (len(p.variants), len(p.steps), fmt(real[1]).split(' (')[0]), F(MONO, 24), MUTED)
    # Partnerband
    cv.rect(160, 3300, W - 160, 3760, fill=(30, 43, 46))
    cv.track(220, 3340, 'PARTNER IN DEN PROZESSEN  (siehe 05e)', F(MONO, 30), (168, 196, 224), 6)
    x = 220
    for gname, plist in GROUPS:
        cv.text(x, 3410, gname, F(SANSB, 38), PAPER)
        yy = 3470
        for pn in plist:
            cv.text(x, yy, pn.split(' (')[0], F(SANS, 28), (200, 210, 208))
            yy += 36
        x += (W - 440) / 4
    cv.save('prozess-landkarte.png')


def balken():
    rows = []
    for p in P:
        ideal, real, path = results(p.id, p.variants[0])
        rows.append((p, ideal, real))
    rows.sort(key=lambda r: -r[2][1])
    W = 5600
    RH = 84
    H = 560 + len(rows) * RH + 260
    cv = Cv(W, H)
    head(cv, 'DURCHLAUFZEITEN  ·  ENTWURF 2026-11-23', 'Von Minuten bis Monaten', 'Je Prozess die erste Variante; realistisch (Kalendertage mit Teamengpass); logarithmische Zeitachse; Werte sind überwiegend Annahmen')
    x0, x1 = 1900, 5300
    dmin, dmax = 0.01, 1500.0

    def X(dd):
        dd = max(dd, dmin)
        return x0 + (math.log(dd) - math.log(dmin)) / (math.log(dmax) - math.log(dmin)) * (x1 - x0)
    ticks = [(1 / 96.0, '15 min'), (1 / 24.0, '1 Std.'), (1, '1 Tag'), (7, '1 Woche'), (30, '1 Monat'), (365, '1 Jahr')]
    top = 500
    for v, lab in ticks:
        cv.line(X(v), top, X(v), top + len(rows) * RH + 20, HAIR, 2)
        cv.text(X(v), top - 40, lab, F(MONO, 28), MUTED, 'ma')
    colmap = {'Führung': C_M, 'Kern': C_K, 'Unterstützung': C_U}
    for i, (p, ideal, real) in enumerate(rows):
        y = top + i * RH
        col = colmap[p.typ]
        cv.text(160, y + RH / 2, p.id, F(SERIFI, 44), col, 'lm')
        nm = p.name if len(p.name) < 44 else p.name[:42] + '…'
        cv.text(300, y + RH / 2, nm, F(SANS, 32), INK, 'lm')
        cv.rect(x0, y + 22, X(real[1]), y + RH - 22, fill=col)
        cv.line(X(real[0]), y + RH / 2, X(real[2]), y + RH / 2, INK, 3)
        cv.line(X(real[0]), y + 22, X(real[0]), y + RH - 22, INK, 3)
        cv.line(X(real[2]), y + 22, X(real[2]), y + RH - 22, INK, 3)
        ix = X(ideal[1])
        cv.d.polygon([((ix) * S, (y + RH / 2 - 14) * S), ((ix + 14) * S, (y + RH / 2) * S), ((ix) * S, (y + RH / 2 + 14) * S), ((ix - 14) * S, (y + RH / 2) * S)], fill=PAPER, outline=INK)
        cv.text(X(real[2]) + 20, y + RH / 2, fmt(real[1]).split(' (')[0], F(MONO, 26), INK, 'lm')
    ly = top + len(rows) * RH + 90
    cv.rect(160, ly, 200, ly + 30, fill=C_K)
    cv.text(220, ly + 15, 'Balken: realistisch, normal', F(SANS, 30), INK, 'lm')
    cv.line(900, ly + 15, 980, ly + 15, INK, 3)
    cv.text(1000, ly + 15, 'minimal bis maximal', F(SANS, 30), INK, 'lm')
    cv.d.polygon([(1560 * S, (ly + 1) * S), (1574 * S, (ly + 15) * S), (1560 * S, (ly + 29) * S), (1546 * S, (ly + 15) * S)], fill=PAPER, outline=INK)
    cv.text(1590, ly + 15, 'ideal (Arbeitstage, normal)', F(SANS, 30), INK, 'lm')
    cv.rect(2300, ly, 2330, ly + 30, fill=C_M); cv.text(2350, ly + 15, 'Führung', F(SANS, 30), INK, 'lm')
    cv.rect(2600, ly, 2630, ly + 30, fill=C_K); cv.text(2650, ly + 15, 'Kern', F(SANS, 30), INK, 'lm')
    cv.rect(2820, ly, 2850, ly + 30, fill=C_U); cv.text(2870, ly + 15, 'Unterstützung', F(SANS, 30), INK, 'lm')
    cv.save('prozess-durchlaufzeiten.png')


def netzplan():
    ef_n, es_n, efs_n, path_n = programm(1, 'real')
    pr = [programm(k, 'real')[0] for k in range(3)]
    W, H = 5600, 2700
    cv = Cv(W, H)
    head(cv, 'PROGRAMM-NETZPLAN  ·  ENTWURF 2026-11-23', 'Der Weg zum Pilotstart', 'Aufbaujahr als Netzplan (realistisch, normal); Aufbaubeginn %s (Annahme A-22); rot = kritischer Pfad' % START.strftime('%d.%m.%Y'))
    x0, x1 = 1800, 5380
    top, RH = 560, 112
    horizon = max(pr) * 1.04
    X = lambda dd: x0 + dd / horizon * (x1 - x0)
    m = 0
    while True:
        dt = date(START.year + (START.month - 1 + m) // 12, (START.month - 1 + m) % 12 + 1, 1)
        dd = (dt - START).days
        if dd > horizon:
            break
        if m % 3 == 0:
            cv.line(X(dd), top - 10, X(dd), top + len(PROGRAMM) * RH + 10, HAIR, 2)
            cv.text(X(dd), top - 48, mon(dt), F(MONO, 26), MUTED, 'ma')
        m += 1
    ybot = top + len(PROGRAMM) * RH + 30
    for k, (lab, v) in enumerate(zip(['minimal', 'normal', 'maximal'], pr)):
        xx = X(v)
        cv.line(xx, top - 10, xx, ybot + 30, (150, 160, 158), 3)
        cv.text(xx - 14, ybot + 44, '%s: %s' % (lab, mon(d(v))), F(MONO, 26), INK, 'ra' if k == 2 else 'la')
    for i, nd in enumerate(PROGRAMM):
        nid = nd[0]
        y = top + i * RH
        crit = nid in path_n
        col = C_X if crit else (C_K if nd[2] and nd[2][0] == 'K' else C_M if nd[2] and nd[2][0] == 'M' else C_U)
        cv.text(160, y + RH / 2, nid, F(SERIFI, 52), col, 'lm')
        nm = nd[1]
        lines = cv.wrap(nm, F(SANS, 28), 1500)
        for j, ln in enumerate(lines[:2]):
            cv.text(260, y + RH / 2 + (j - (len(lines[:2]) - 1) / 2) * 34, ln, F(SANS, 28), INK, 'lm')
        if efs_n[nid] > es_n[nid]:
            cv.rect(X(es_n[nid]), y + 28, X(efs_n[nid]), y + RH - 28, fill=col)
            lab_ = fmt(efs_n[nid] - es_n[nid]).split(' (')[0]
            cv.rect(X(efs_n[nid]) + 8, y + RH / 2 - 20, X(efs_n[nid]) + 28 + cv.tw(lab_, F(MONO, 24)), y + RH / 2 + 20, fill=BG)
            cv.text(X(efs_n[nid]) + 16, y + RH / 2, lab_, F(MONO, 24), INK, 'lm')
        else:
            cv.d.polygon([(X(es_n[nid]) * S, (y + 28) * S), ((X(es_n[nid]) + 28) * S, (y + RH / 2) * S), (X(es_n[nid]) * S, (y + RH - 28) * S)], fill=col)
    cv.save('prozess-netzplan.png')


def oekosystem():
    ps = partner_steps()
    W, H = 5600, 2700
    cv = Cv(W, H)
    head(cv, 'ÖKOSYSTEM  ·  ENTWURF 2026-11-23', 'Plattform im Zentrum, Partner an festen Schnittstellen', 'Chips zeigen die Prozesse, in denen der Partner mitwirkt (05c); gemeinsame Standards P-1 bis P-15, SLA, Audit und Exit (05e)')
    cx, cy = W / 2, 1480
    cv.circ(cx, cy, 330, fill=INK)
    cv.circ(cx, cy, 360, outline=HAIR, w=3)
    cv.text(cx, cy - 120, 'WallShare', F(SERIF, 88), PAPER, 'mm')
    for j, ln in enumerate(['App und Marktplatzlogik', 'Gadget-Steuerung, Daten', 'Marke, Akquise, Support', 'Steuerung und Qualität']):
        cv.text(cx, cy - 20 + j * 52, ln, F(SANS, 36), (200, 210, 208), 'mm')
    cv.text(cx, cy + 215, 'M3  ·  M5  ·  M6  ·  M7', F(MONO, 28), (168, 196, 224), 'mm')
    quad = [('Technik', (160, 480), C_M), ('Abwicklung', (W / 2 + 460, 480), C_K), ('Vertrieb und Service', (160, 1560), C_U), ('Beratung und Ämter', (W / 2 + 460, 1560), C_X)]
    cwid = W / 2 - 620
    for (gname, plist), (qn, (qx, qy), col) in zip(GROUPS, quad):
        cv.track(qx, qy, gname.upper(), F(MONO, 34), col, 7)
        cv.line(qx, qy + 56, qx + cwid, qy + 56, col, 4)
        yy = qy + 90
        for pn in plist:
            ids = sorted({p.id for p, _ in ps.get(pn, [])}, key=lambda s_: (s_[0], int(''.join(ch for ch in s_ if ch.isdigit()))))
            cv.rect(qx, yy, qx + cwid, yy + 150, fill=CARD, outline=HAIR, w=2.5)
            cv.rect(qx, yy, qx + 12, yy + 150, fill=col)
            cv.text(qx + 40, yy + 38, pn, F(SANSB, 38), INK, 'lm')
            cv.text(qx + 40, yy + 100, '  ·  '.join(ids) if ids else 'M5, M6', F(MONO, 28), MUTED, 'lm')
            yy += 170
        # Verbindung zur Mitte
        tx = qx + cwid if qx < W / 2 else qx
        ty = qy + 300 if qy < cy else qy + 90
        cv.line(tx, ty, cx + (-330 if qx < W / 2 else 330) * 0.8, cy + (-230 if qy < cy else 230) * 0.8, col, 5)
    cv.save('prozess-oekosystem.png')


def main():
    os.makedirs(GR, exist_ok=True)
    R_.write_05c()
    write_05d()
    write_05e()
    landkarte_full()
    balken()
    netzplan()
    oekosystem()
    print('fertig')
