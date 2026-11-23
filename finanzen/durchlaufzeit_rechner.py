# -*- coding: utf-8 -*-
"""Rechenmodell Durchlaufzeiten (WallShare).

Aufruf (aus dem Repo-Wurzelverzeichnis):  python3 finanzen/durchlaufzeit_rechner.py
Liest finanzen/durchlaufzeit_daten.py und schreibt:
  kapitel/05c-prozesse.md, kapitel/05d-durchlaufzeiten.md (Tabellen und Diagramme aus den Daten)
  praesentation/grafiken/prozess-*.png
Szenarien: 0 = min, 1 = normal, 2 = max. Teamverfügbarkeit je Rolle (A-28): 10 / 7,5 / 5 Stunden je Woche (aus A-05).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from durchlaufzeit_daten import P, PROGRAMM, A36, R  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H_WEEK = [10.0, 7.5, 5.0]
SC = ['min', 'normal', 'max']
PROC = {p.id: p for p in P}
_memo = {}


# ------------------------------------------------------------------ Grundfunktionen
def times_for(st, variant):
    t = st.times
    if isinstance(t, dict):
        return t.get(variant, t.get('*'))
    return t


def active(proc, variant, subset=None):
    out = []
    for st in proc.steps:
        if st.var is not None and variant not in st.var:
            continue
        if subset is not None and st.id not in subset:
            continue
        out.append(st)
    return out


def dur(st, proc, variant, k, mode, hweek=None):
    if st.kind == 'r':
        return total(st.ref[0], st.ref[1], k, mode, hweek)[0]
    t = times_for(st, variant)
    if t is None:
        raise ValueError('Zeit fehlt: %s %s' % (proc.id, st.id))
    v = t[k]
    hw = (hweek if hweek else H_WEEK[k])
    if mode == 'ideal':
        return {'i': v / 8.0, 'e': v, 'a': v / 24.0, 'c': v * 5.0 / 7.0}[st.kind]
    return {'i': v / hw * 7.0, 'e': v * 7.0 / 5.0, 'a': v / 24.0, 'c': v}[st.kind]


def total(pid, variant, k, mode, hweek=None, subset=None):
    key = (pid, variant, k, mode, hweek, tuple(subset) if subset else None)
    if key in _memo:
        return _memo[key]
    proc = PROC[pid]
    steps = active(proc, variant, subset)
    ids = {s.id for s in steps}
    ef, via = {}, {}
    for st in steps:
        pr = [p for p in st.preds if p in ids]
        start = 0.0
        best = None
        for p in pr:
            if ef[p] >= start:
                start = ef[p]
                best = p
        ef[st.id] = start + dur(st, proc, variant, k, mode, hweek)
        via[st.id] = best
    if not ef:
        res = (0.0, {}, [], steps)
    else:
        end = max(ef, key=lambda x: ef[x])
        path = []
        cur = end
        while cur is not None:
            path.append(cur)
            cur = via[cur]
        res = (ef[end], ef, path[::-1], steps)
    _memo[key] = res
    return res


def dec(x, n=1):
    s = ('%.' + str(n) + 'f') % x
    return s.replace('.', ',')


def fmt(d):
    """Dauer in Tagen als Text (Stunden/Minuten unter einem Tag)."""
    if d < 1.0 / 24.0 * 0.999:
        return '%d min' % max(1, round(d * 24 * 60))
    if d < 1.0:
        h = d * 24
        return (dec(h) + ' h') if h < 10 else ('%d h' % round(h))
    if d < 20:
        return dec(d) + ' Tage'
    if d < 60:
        return '%d Tage' % round(d)
    return '%d Tage (%s Mon.)' % (round(d), dec(d / 30.4))


def fmtr(a, b, c):
    return ' / '.join(fmt(x) for x in (a, b, c))


def evid(src):
    toks = [t for t in src.replace('+', ' ').split()]
    cls = 'A'
    for t in toks:
        if t.startswith('Q-'):
            return 'Q'
        if t.startswith('S-'):
            cls = 'S' if cls == 'A' else cls
        if t.startswith('B-') and cls == 'A':
            cls = 'B'
    if cls == 'A' and all(t.startswith('M') for t in toks):
        return 'ref'
    return cls


def native(st, variant):
    t = times_for(st, variant)
    if st.kind == 'r':
        return 'Verweis'
    if st.kind == 'i':
        return ' / '.join(dec(x, 2 if x < 1 else 1) for x in t) + ' h'
    if st.kind == 'e':
        return ' / '.join(dec(x, 1) for x in t) + ' AT'
    if st.kind == 'c':
        return ' / '.join(dec(x, 1) for x in t) + ' KT'
    if st.kind == 'a':
        if max(t) < 1:
            return ' / '.join('%d' % round(x * 60) for x in t) + ' min'
        return ' / '.join(dec(x, 2 if x < 1 else 1) for x in t) + ' h'
    return ''


KIND = {'i': 'intern (h)', 'e': 'extern (AT)', 'a': 'Echtzeit (h)', 'c': 'Frist/Wartezeit (KT)', 'r': 'Verweis'}
EVN = {'Q': 'belegt', 'S': 'sekundär', 'B': 'Beschluss/Repo', 'A': 'Annahme', 'ref': 'Verweis'}


def results(pid, variant):
    ideal = [total(pid, variant, k, 'ideal')[0] for k in range(3)]
    real = [total(pid, variant, k, 'real')[0] for k in range(3)]
    path = total(pid, variant, 1, 'real')[2]
    return ideal, real, path


def evidence_counts(pid):
    proc = PROC[pid]
    c = {'Q': 0, 'S': 0, 'B': 0, 'A': 0, 'ref': 0}
    for st in proc.steps:
        c[evid(st.src)] += 1
    return c


def mer_label(st, variant_names):
    txt = st.id + ' ' + st.name
    txt = txt.replace('`', '').replace('"', "'").replace('<', '‹').replace('>', '›')
    if len(txt) > 70:
        words, lines, cur = txt.split(' '), [], ''
        for w in words:
            if len(cur) + len(w) + 1 > 36 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + ' ' + w).strip()
        lines.append(cur)
        txt = '<br/>'.join(lines)
    own = st.owner.replace('`', '').replace('"', "'")
    return '%s<br/><i>%s · %s</i>' % (txt, own, native(st, variant_names[0]) if st.var is None or variant_names[0] in st.var else native(st, sorted(st.var)[0]))


def mermaid(proc):
    v0 = proc.variants[0]
    crit = set(total(proc.id, v0, 1, 'real')[2])
    lines = ['```mermaid', 'flowchart TD']
    for st in proc.steps:
        label = mer_label(st, [v0])
        if st.var is not None and len(st.var) < len(proc.variants):
            tags = ', '.join(sorted(x.split(' (')[0] for x in st.var))
            label += '<br/><b>nur: %s</b>' % tags.replace('"', "'")
        lines.append('    s%s["%s"]' % (st.id, label))
    for st in proc.steps:
        for p in st.preds:
            lines.append('    s%s --> s%s' % (p, st.id))
    groups = {}
    for st in proc.steps:
        groups.setdefault(st.kind, []).append('s' + st.id)
    for kd, ids in groups.items():
        lines.append('    class %s k%s' % (','.join(ids), kd))
    lines.append('    classDef ki fill:#E3F0EB,stroke:#2E6F5E,color:#1E2B2E')
    lines.append('    classDef ke fill:#E4ECF6,stroke:#2F5F8F,color:#1E2B2E')
    lines.append('    classDef ka fill:#EEEEEA,stroke:#6B7774,color:#1E2B2E')
    lines.append('    classDef kc fill:#F6EBD3,stroke:#B9811F,color:#1E2B2E')
    lines.append('    classDef kr fill:#EADFF0,stroke:#6A4C93,color:#1E2B2E')
    c_ids = ['s' + x for x in crit]
    lines.append('    class %s crit' % ','.join(c_ids))
    lines.append('    classDef crit stroke:#B0503B,stroke-width:4px')
    lines.append('```')
    return '\n'.join(lines)


def kpi_target(proc, tgt):
    v0 = proc.variants[0]
    if tgt == '@TOT':
        ideal, real, path = results(proc.id, v0)
        return 'Vorschlag ≤ %s (realistisch, normal, Variante „%s“)' % (fmt(real[1]), v0.split(' (')[0])
    if tgt.startswith('@EF:'):
        sid = tgt[4:]
        _, ef, _, _ = total(proc.id, v0, 1, 'real')
        if sid in ef:
            return 'Vorschlag ≤ %s (realistisch, normal, Schritt %s)' % (fmt(ef[sid]), sid)
    if tgt == 'Zielwert aus 05d':
        return kpi_target(proc, '@TOT')
    return tgt


# ------------------------------------------------------------------ Programm-Netzplan
def programm(k, mode):
    nodes = {n[0]: n for n in PROGRAMM}
    ef, es, via = {}, {}, {}
    for n in PROGRAMM:
        nid, name, pid, var, subset, preds = n
        if pid is None:
            d = 0.0
            if nid == 'N':
                d = A36[k] * (5.0 / 7.0 if mode == 'ideal' else 1.0)
        else:
            d = total(pid, var, k, mode, None, subset)[0]
        start, best = 0.0, None
        for p in preds:
            if ef[p] >= start:
                start, best = ef[p], p
        es[nid], ef[nid], via[nid] = start, start + d, best
    path, cur = [], 'P'
    while cur is not None:
        path.append(cur)
        cur = via[cur]
    return ef['P'], es, ef, path[::-1]


# ------------------------------------------------------------------ Ausgabe: 05c
def write_05c():
    L = []
    a = L.append
    a('# 5c Prozesse: Landkarte und vollständige Dokumentation (Entwurf)')
    a('')
    a('Stand: 2026-11-23 · Status: **Entwurf, Gruppe entscheidet und prüft** · Aufgabe N-11 (`ABGABENPLAN.md`) · Verantwortlich: Ben')
    a('')
    a('Diese Datei dokumentiert **alle Prozesse des Unternehmens** (Führung, Kern, Unterstützung) in Aufbaujahr, Pilot und Skalierung. Die Durchlaufzeiten je Prozess und Variante, die Methode und die Datenbasis stehen in `kapitel/05d-durchlaufzeiten.md`; die dauerhafte Qualitätssicherung und die Einbindung der Partner in diese Prozesse in `kapitel/05e-qualitaetssicherung-partner.md`. **Diese Datei und die Tabellen in 05d werden aus `finanzen/durchlaufzeit_daten.py` erzeugt** (`python3 finanzen/durchlaufzeit_rechner.py`); Änderungen an Schritten oder Zeiten gehören in die Datendatei, nicht von Hand in die Markdown-Dateien.')
    a('')
    a('**Grundlagen:** `kapitel/00d-geschaeftsmodell-zielmarkt-beschluesse.md`, `kapitel/02-produkt-dienstleistung.md`, `Produktpolitik/Produktpolitik.md`, `kapitel/04a-marketing-mix-4p.md`, `kapitel/05a-ressourcen.md`, `kapitel/05b-rollen-kompetenzbereiche.md`, `kapitel/07a-kostenstruktur.md`, `GIT-ZUSAMMENARBEIT.md`, `ONBOARDING.md`, `recherche/zahlungsdienstleister.md`. **Regel für Zahlen:** Zeiten stehen mit Quelle (Q, S, B) oder als Annahme mit ID (A-27 bis A-36).')
    a('')
    a('## 1 Aufbau und Lesehilfe')
    a('- **Prozessklassen** wie im Prozessmanagement üblich: **Führungsprozesse (M)** steuern das Unternehmen, **Kernprozesse (K)** erzeugen den Kundennutzen, **Unterstützungsprozesse (U)** stellen Voraussetzungen bereit.')
    a('- **Je Prozess:** Steckbrief (Ziel, Auslöser, Ergebnis, Verantwortliche, Partner, Schnittstellen, Kennzahlen, Risiken, Änderung bei Skalierung), **Ablauftabelle** (alle Schritte mit Verantwortlichem, Schrittart, Vorgängern, Zeitspanne und Quelle) und **Ablaufdiagramm** (Mermaid, wird auf GitHub dargestellt).')
    a('- **Varianten** (mehrere Wege): Ein Prozess hat mehrere Varianten, wenn derselbe Auslöser über verschiedene Wege zum Ergebnis führt (z. B. Selbstinstallation oder Elektriker). Schritte, die nicht für alle Varianten gelten, tragen in der Tabelle die Spalte „Variante“.')
    a('- **Schrittarten:** **intern** = Arbeit des Teams in Personenstunden (wird mit der begrenzten Teamzeit A-05 gestreckt); **extern** = Dauer bei einem Partner, einer Behörde oder Prüfstelle in Arbeitstagen (AT); **Echtzeit** = automatisch oder in Echtzeit ablaufend, in Stunden; **Frist/Wartezeit** = Kalenderfrist oder Wartezeit in Kalendertagen (KT); **Verweis** = Dauer eines anderen Prozesses.')
    a('- **Zeitspanne** = Minimum / normal / Maximum in der Einheit der Schrittart. **Quelle:** **Q-nn** belegt, **S-nn** sekundär, **B-nn** Beschluss oder Repo-Regel, **A-nn** Annahme (`recherche/durchlaufzeiten-quellen.md`, `ANNAHMEN-GLOSSAR.md`).')
    a('- **Diagrammfarben:** grün = intern, blau = extern, grau = Echtzeit, gelb = Frist/Wartezeit, violett = Verweis; **rot umrandet** = kritischer Pfad der ersten Variante (realistisch, normal).')
    a('- **Rollen:** R1 Damian (Produkt, Software), R2 Jannik (Hardware, Zertifizierung, Logistik), R3 Niclas (Anbieter-Akquise, Pilot), R4 Gregor (Marketing, Marke), R5 Tim (Finanzen, Förderung), R6 Ben (Recht, Partner, Organisation) nach `05b`.')
    a('')
    a('## 2 Prozesslandkarte')
    a('![Prozesslandkarte](../praesentation/grafiken/prozess-landkarte.png)')
    a('')
    a('| ID | Prozess | Klasse | Phase | Verantwortlich | Varianten | Schritte |')
    a('|---|---|---|---|---|---|---|')
    for p in P:
        a('| [%s](#%s) | %s | %s | %s | %s | %d | %d |' % (p.id, p.id.lower(), p.name, p.typ, p.phase, p.verantw, len(p.variants), len(p.steps)))
    a('')
    a('Zusammen **%d Prozesse**, **%d Varianten**, **%d Schritte**.' % (len(P), sum(len(p.variants) for p in P), sum(len(p.steps) for p in P)))
    a('')
    a('## 3 Prozessketten über die Prozesse hinweg')
    a('| Kette | Verlauf |')
    a('|---|---|')
    a('| Anbieter gewinnen und aktivieren | K1 → K12 (Kompatibilität) → K2 (inklusive Zahlungs-KYC und Gadget) → K6 (erste Auszahlung) |')
    a('| Ladevorgang | K3 (Fahrer-Onboarding) → K4 → K6; Nichtnutzung K5; Störung K7; Schaden K8; Streit K9 |')
    a('| Gadget-Lebenszyklus | K14 → K15 → K2 → (K11 bei Defekt) → K10 (Rückgabe) |')
    a('| Partner | M5 → (Betrieb mit M6) → M7; jeder Partnerschritt in K- und U-Prozessen setzt M5 voraus |')
    a('| Qualitätsregelkreis | alle Prozesse liefern Kennzahlen → M3 → Maßnahmen → M1/M2 → geänderte Prozesse (diese Datei) |')
    a('| Recht und Zulassung | U1 → U2 → U3, U4 → K14 (Gates N-2, N-3) → Pilotstart |')
    a('')
    a('## 4 Prozessbeschreibungen')
    a('')
    for p in P:
        a('### %s' % p.id)
        a('')
        a('**%s %s**' % (p.id, p.name))
        a('')
        a('| Feld | Inhalt |')
        a('|---|---|')
        a('| Klasse und Phase | %s · %s |' % (p.typ, p.phase))
        a('| Ziel | %s |' % p.ziel)
        a('| Auslöser | %s |' % p.ausloeser)
        a('| Ergebnis | %s |' % p.ergebnis)
        a('| Verantwortlich | %s · Entscheidung: %s |' % (p.verantw, p.entscheidet))
        a('| Partner und Dritte | %s |' % p.partner)
        a('| Schnittstellen zu | %s |' % p.schnittstellen)
        a('| Varianten (Wege) | %s |' % '; '.join('%d) %s' % (i + 1, v) for i, v in enumerate(p.variants)))
        a('| Kennzahlen (Qualität) | %s |' % '; '.join('%s: %s' % (kn, kpi_target(p, tg)) for kn, tg in p.kpis))
        a('| Risiken und Fehlerfälle | %s |' % p.risiken)
        a('| Änderung bei Skalierung | %s |' % p.skalierung)
        ideal, real, path = results(p.id, p.variants[0])
        a('| Durchlaufzeit (Variante 1, realistisch, min / normal / max) | %s (Details und weitere Varianten: 05d) |' % fmtr(*real))
        a('')
        a('**Ablauf**')
        a('')
        a('| Nr. | Schritt | Verantwortlich | Art | Vorgänger | Zeit (min / normal / max) | Quelle | Variante |')
        a('|---|---|---|---|---|---|---|---|')
        for st in p.steps:
            if st.kind == 'r':
                tm = 'Dauer von %s, %s' % (st.ref[0], st.ref[1].split(' (')[0])
            else:
                tm = native(st, p.variants[0] if (st.var is None or p.variants[0] in st.var) else sorted(st.var)[0])
            vs = 'alle' if st.var is None or len(st.var) == len(p.variants) else ', '.join(sorted(x.split(' (')[0] for x in st.var))
            a('| %s | %s | %s | %s | %s | %s | %s | %s |' % (st.id, st.name, st.owner, KIND[st.kind], ', '.join(st.preds) if st.preds else '–', tm, st.src, vs))
        a('')
        if any(isinstance(st.times, dict) for st in p.steps):
            a('Hinweis: Bei Schritten mit unterschiedlichen Zeiten je Variante zeigt die Tabelle die Werte der ersten Variante, in der der Schritt vorkommt; die Werte je Variante stehen in der Datendatei und fließen in die Berechnung in 05d ein.')
            a('')
        a(mermaid(p))
        a('')
    open(os.path.join(ROOT, 'kapitel/05c-prozesse.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')


# ------------------------------------------------------------------ Ausgabe: 05d (Tabellen)
def tables_05d():
    out = {}
    # Ergebnis je Prozess/Variante
    L = ['| Prozess | Variante | Ideal in Arbeitstagen (min / normal / max) | Realistisch in Kalendertagen (min / normal / max) | Streckung (normal) | Engpass im kritischen Pfad (normal) |',
         '|---|---|---|---|---|---|']
    for p in P:
        for v in p.variants:
            ideal, real, path = results(p.id, v)
            _, ef, _, steps = total(p.id, v, 1, 'real')
            stmap = {s.id: s for s in steps}
            prev = 0.0
            best, bd = None, -1
            for sid in path:
                d = ef[sid] - prev
                prev = ef[sid]
                if d > bd:
                    best, bd = sid, d
            bs = stmap[best]
            streck = (real[1] / ideal[1]) if ideal[1] > 0 else 0
            L.append('| %s %s | %s | %s | %s | %s× | Schritt %s: %s (%s) |' % (
                p.id, p.name.split(' (')[0], v, fmtr(*ideal), fmtr(*real), dec(streck), best, bs.name, fmt(bd)))
    out['ergebnis'] = '\n'.join(L)
    # Datenbasis
    L = ['| Prozess | Schritte | belegt (Q) | sekundär (S) | Beschluss/Repo (B) | Annahme (A) | Verweis |', '|---|---|---|---|---|---|---|']
    tot = {'Q': 0, 'S': 0, 'B': 0, 'A': 0, 'ref': 0}
    for p in P:
        c = evidence_counts(p.id)
        for k in tot:
            tot[k] += c[k]
        L.append('| %s %s | %d | %d | %d | %d | %d | %d |' % (p.id, p.name.split(' (')[0], len(p.steps), c['Q'], c['S'], c['B'], c['A'], c['ref']))
    n = sum(tot.values())
    L.append('| **Summe** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |' % (n, tot['Q'], tot['S'], tot['B'], tot['A'], tot['ref']))
    out['daten'] = '\n'.join(L)
    out['daten_tot'] = (n, tot)
    # Programm
    L = ['| Knoten | Arbeitspaket | Start (normal) | Dauer (normal) | Ende (normal) | Vorgänger |', '|---|---|---|---|---|---|']
    ef_n, es_n, efs_n, path_n = programm(1, 'real')
    for nd in PROGRAMM:
        nid = nd[0]
        L.append('| %s | %s | Tag %d | %s | Tag %d | %s |' % (nid, nd[1], round(es_n[nid]), fmt(efs_n[nid] - es_n[nid]) if efs_n[nid] > es_n[nid] else '0', round(efs_n[nid]), ', '.join(nd[5]) if nd[5] else '–'))
    out['programm'] = '\n'.join(L)
    prog = {}
    for mode in ('ideal', 'real'):
        prog[mode] = [programm(k, mode) for k in range(3)]
    out['prog'] = prog
    return out


if __name__ == '__main__':
    import durchlaufzeit_ausgabe
    durchlaufzeit_ausgabe.main()
