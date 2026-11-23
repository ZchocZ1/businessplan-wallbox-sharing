# -*- coding: utf-8 -*-
"""Erzeugt praesentation/grafiken/prozessketten.pdf (Vektor-PDF, alle Prozesse untereinander).

Benötigt reportlab (nicht Teil des Repos):  python3 -m venv venv && venv/bin/pip install reportlab
Aufruf aus dem Repo-Wurzelverzeichnis:       venv/bin/python finanzen/prozessketten_pdf.py
Datenquelle: finanzen/durchlaufzeit_daten.py, Rechenmodell: finanzen/durchlaufzeit_rechner.py
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

import durchlaufzeit_rechner as RM
from durchlaufzeit_rechner import P, PROC, total, results, fmt, fmtr, dec, native, evid, programm
from durchlaufzeit_daten import PROGRAMM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'praesentation/grafiken/prozessketten.pdf')
FD = '/Users/bengerlach/.claude/skills/canvas-design/canvas-fonts/'
for nm, fn in [('Sans', 'InstrumentSans-Regular.ttf'), ('SansB', 'InstrumentSans-Bold.ttf'), ('Serif', 'InstrumentSerif-Regular.ttf'),
               ('SerifI', 'InstrumentSerif-Italic.ttf'), ('Mono', 'DMMono-Regular.ttf')]:
    pdfmetrics.registerFont(TTFont(nm, FD + fn))

W, H = 2600.0, 3677.0
MX = 70.0
NW, NH, GAP = 140.0, 100.0, 34.0
BG = (0.937, 0.922, 0.886)
CARD = (0.980, 0.973, 0.953)
INK = (0.118, 0.169, 0.180)
MUTED = (0.42, 0.467, 0.455)
HAIR = (0.81, 0.784, 0.729)
CL = {'Führung': (0.184, 0.373, 0.561), 'Kern': (0.18, 0.435, 0.369), 'Unterstützung': (0.725, 0.506, 0.122), 'Netz': (0.416, 0.298, 0.576)}
CRIT = (0.69, 0.314, 0.231)
KF = {'i': ((0.890, 0.941, 0.922), (0.18, 0.435, 0.369)), 'e': ((0.894, 0.925, 0.965), (0.184, 0.373, 0.561)),
      'a': ((0.933, 0.933, 0.918), (0.42, 0.467, 0.455)), 'c': ((0.965, 0.922, 0.827), (0.725, 0.506, 0.122)),
      'r': ((0.918, 0.875, 0.941), (0.416, 0.298, 0.576))}
KN = {'i': 'INTERN', 'e': 'EXTERN', 'a': 'ECHTZEIT', 'c': 'FRIST/WARTEN', 'r': 'VERWEIS'}
EV = {'Q': (0.18, 0.435, 0.369), 'S': (0.725, 0.506, 0.122), 'B': (0.184, 0.373, 0.561), 'A': (0.62, 0.64, 0.63), 'ref': (0.416, 0.298, 0.576)}


class Nd:
    def __init__(self, id, name, owner, kind, preds, time, src, tags=None, crit=False, diff=False):
        self.id, self.name, self.owner, self.kind, self.preds = id, name, owner, kind, preds
        self.time, self.src, self.tags, self.crit, self.diff = time, src, tags, crit, diff
        self.lvl = 0
        self.row = 0.0


def sw(t, f, s):
    return pdfmetrics.stringWidth(t, f, s)


def wrap(t, f, s, mw, maxl=None):
    words, lines, cur = t.split(' '), [], ''
    for w in words:
        c = (cur + ' ' + w).strip()
        if sw(c, f, s) <= mw:
            cur = c
        else:
            if cur:
                lines.append(cur)
            while sw(w, f, s) > mw and len(w) > 4:
                k = len(w)
                while k > 3 and sw(w[:k], f, s) > mw:
                    k -= 1
                lines.append(w[:k])
                w = w[k:]
            cur = w
    lines.append(cur)
    if maxl and len(lines) > maxl:
        lines = lines[:maxl]
        lines[-1] = lines[-1].rstrip() + '…'
    return lines


# ------------------------------------------------------------------ Knoten aus den Daten
def proc_nodes(p):
    v0 = p.variants[0]
    crit = set(total(p.id, v0, 1, 'real')[2])
    out = []
    for st in p.steps:
        if st.kind == 'r':
            t = 'Dauer %s (%s)' % (st.ref[0], st.ref[1].split(' (')[0])
        else:
            vv = v0 if (st.var is None or v0 in st.var) else sorted(st.var, key=lambda x: p.variants.index(x))[0]
            t = native(st, vv)
        tags = None
        if st.var is not None and len(st.var) < len(p.variants):
            tags = sorted(p.variants.index(x) + 1 for x in st.var)
        diff = isinstance(st.times, dict) and len({tuple(v) for v in st.times.values()}) > 1
        out.append(Nd(st.id, st.name, st.owner, st.kind, list(st.preds), t, st.src, tags, st.id in crit, diff))
    return out


def netz_nodes():
    ef, es, efs, path = programm(1, 'real')
    out = []
    for nid, name, pid, var, subset, preds in PROGRAMM:
        d_ = efs[nid] - es[nid]
        t = ('%s' % fmt(d_).split(' (')[0]) if d_ > 0 else 'Meilenstein'
        out.append(Nd(nid, name, pid if pid else 'Annahme A-36' if nid == 'N' else 'Ziel', 'r', list(preds), t, 'Modell 05d', None, nid in path))
    return out


# ------------------------------------------------------------------ Layout
def layout(nodes):
    byid = {n.id: n for n in nodes}
    for n in nodes:
        pr = [p for p in n.preds if p in byid]
        n.lvl = 1 + max(byid[p].lvl for p in pr) if pr else 0
    L = max(n.lvl for n in nodes) + 1
    cols = [[n for n in nodes if n.lvl == l] for l in range(L)]
    for ci, col in enumerate(cols):
        for i, n in enumerate(col):
            n.row = float(i)
    for _ in range(4):
        for ci in range(1, L):
            for n in cols[ci]:
                pr = [byid[p] for p in n.preds if p in byid]
                n.bary = sum(x.row for x in pr) / len(pr) if pr else n.row
            cols[ci].sort(key=lambda n: n.bary)
            for i, n in enumerate(cols[ci]):
                n.row = float(i)
    mr = max(len(c) for c in cols)
    for col in cols:
        off = (mr - len(col)) / 2.0
        for i, n in enumerate(col):
            n.row = i + off
    return byid, L, mr


def band_height(p_meta, nodes, mr, lanes, variants, cw):
    return None


class Band:
    pass


def measure_steck(c, p, bw):
    cols = 4
    cg = 26.0
    cwid = (bw - cg * (cols - 1)) / cols
    blocks = [
        [('ZIEL', p.ziel), ('AUSLÖSER', p.ausloeser), ('ERGEBNIS', p.ergebnis)],
        [('VERANTWORTLICH', '%s · Entscheidung: %s' % (p.verantw, p.entscheidet)), ('PARTNER UND DRITTE', p.partner), ('SCHNITTSTELLEN ZU', p.schnittstellen)],
        [('KENNZAHLEN (QUALITÄT)', None)],
        [('RISIKEN UND FEHLERFÄLLE', p.risiken), ('ÄNDERUNG BEI SKALIERUNG', p.skalierung)],
    ]
    lines_per = []
    for b in blocks:
        n = 0
        for lab, tx in b:
            n += 1.5
            if tx is None:
                for kn, tg in p.kpis:
                    n += len(wrap(RM.kpi_target(p, tg) and ('%s: %s' % (kn, RM.kpi_target(p, tg))), 'Sans', 8.2, cwid - 10)) + 0.25
            else:
                n += len(wrap(tx, 'Sans', 8.2, cwid))
            n += 0.6
        lines_per.append(n)
    return blocks, cwid, cg, max(lines_per) * 10.2 + 6


def edges_layout(nodes, byid, L):
    adj = {}
    longs = []
    for n in nodes:
        for p in n.preds:
            if p not in byid:
                continue
            a = byid[p]
            if n.lvl - a.lvl == 1:
                adj.setdefault(a.lvl, []).append((a, n))
            else:
                longs.append((a, n))
    return adj, longs


def draw_band(c, y0, kind_cls, ident, title, subtitle, right_txt, steck, nodes, variants, resrows, color, legend_tags=True):
    """Zeichnet ein Band ab y0 (von oben gemessen); liefert Höhe."""
    bw = W - 2 * MX
    Y = lambda y: H - y
    y = y0
    # Kopf
    c.setFillColorRGB(*color)
    c.setFont('SerifI', 40)
    c.drawString(MX, Y(y + 36), ident)
    idw = sw(ident, 'SerifI', 40)
    c.setFillColorRGB(*INK)
    c.setFont('SansB', 17)
    c.drawString(MX + max(idw + 18, 84), Y(y + 22), title)
    c.setFillColorRGB(*MUTED)
    c.setFont('Mono', 7.6)
    c.drawString(MX + max(idw + 18, 84), Y(y + 38), subtitle)
    c.setFont('Mono', 7.6)
    c.drawRightString(MX + bw, Y(y + 22), right_txt)
    c.setStrokeColorRGB(*color)
    c.setLineWidth(1.6)
    c.line(MX, Y(y + 48), MX + bw, Y(y + 48))
    y += 62
    # Steckbrief
    if steck:
        blocks, cwid, cg, sh = steck[0], steck[1], steck[2], steck[3]
        for ci, b in enumerate(blocks):
            x = MX + ci * (cwid + cg)
            yy = y
            for lab, tx in b:
                c.setFillColorRGB(*MUTED)
                c.setFont('Mono', 6.6)
                c.drawString(x, Y(yy + 7), lab)
                yy += 15
                c.setFillColorRGB(*INK)
                c.setFont('Sans', 8.2)
                if tx is None:
                    for kn, tg in steck[4]:
                        t = '%s: %s' % (kn, tg)
                        c.setFillColorRGB(*color)
                        c.circle(x + 3, Y(yy + 2.6), 1.6, stroke=0, fill=1)
                        c.setFillColorRGB(*INK)
                        for ln in wrap(t, 'Sans', 8.2, cwid - 10):
                            c.drawString(x + 9, Y(yy + 5.5), ln)
                            yy += 10.2
                        yy += 2.5
                else:
                    for ln in wrap(tx, 'Sans', 8.2, cwid):
                        c.drawString(x, Y(yy + 5.5), ln)
                        yy += 10.2
                yy += 6
        y += sh + 6
    # Varianten-Legende
    if variants:
        x = MX
        c.setFont('Mono', 6.6)
        c.setFillColorRGB(*MUTED)
        c.drawString(x, Y(y + 8), 'VARIANTEN (WEGE)')
        y += 14
        x = MX
        for i, v in enumerate(variants):
            lab = 'V%d' % (i + 1)
            txt = v
            tw_ = sw(txt, 'Sans', 8.2) + 34
            if x + tw_ > MX + bw:
                x = MX
                y += 16
            c.setFillColorRGB(*color)
            c.roundRect(x, Y(y + 11), 22, 12, 3, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1)
            c.setFont('Mono', 6.8)
            c.drawCentredString(x + 11, Y(y + 8.4), lab)
            c.setFillColorRGB(*INK)
            c.setFont('Sans', 8.2)
            c.drawString(x + 27, Y(y + 8.6), txt)
            x += tw_ + 14
        y += 22
    # Ablauf
    byid, Lv, mr = layout(nodes)
    adj, longs = edges_layout(nodes, byid, Lv)
    rowh = NH + 22
    fy = y + 6
    xcol = lambda l: MX + l * (NW + GAP)
    ncy = lambda n: fy + n.row * rowh + NH / 2.0
    chan0 = fy + mr * rowh + 4
    # Kanten zuerst
    c.setLineWidth(0.9)
    gcount = {}
    for lvl, lst in adj.items():
        for k, (a, n) in enumerate(lst):
            xr = xcol(a.lvl) + NW
            xl = xcol(n.lvl)
            xm = xr + GAP * (k + 1) / (len(lst) + 1.0)
            ya, yb = ncy(a), ncy(n)
            crit = a.crit and n.crit
            c.setStrokeColorRGB(*(CRIT if crit else (0.45, 0.5, 0.49)))
            c.setLineWidth(1.5 if crit else 0.9)
            p_ = c.beginPath()
            p_.moveTo(xr, Y(ya))
            p_.lineTo(xm, Y(ya))
            p_.lineTo(xm, Y(yb))
            p_.lineTo(xl, Y(yb))
            c.drawPath(p_, stroke=1, fill=0)
            c.setFillColorRGB(*(CRIT if crit else (0.45, 0.5, 0.49)))
            pa = c.beginPath()
            pa.moveTo(xl, Y(yb))
            pa.lineTo(xl - 5, Y(yb - 2.8))
            pa.lineTo(xl - 5, Y(yb + 2.8))
            pa.close()
            c.drawPath(pa, stroke=0, fill=1)
    for k, (a, n) in enumerate(longs):
        xr = xcol(a.lvl) + NW
        xl = xcol(n.lvl)
        ya, yb = ncy(a), ncy(n)
        cy_ = chan0 + k * 7.0
        o = (k % 4) * 3.0 + 6
        crit = a.crit and n.crit
        c.setStrokeColorRGB(*(CRIT if crit else (0.55, 0.6, 0.59)))
        c.setLineWidth(1.4 if crit else 0.8)
        c.setDash(3, 2)
        p_ = c.beginPath()
        p_.moveTo(xr, Y(ya))
        p_.lineTo(xr + o, Y(ya))
        p_.lineTo(xr + o, Y(cy_))
        p_.lineTo(xl - o, Y(cy_))
        p_.lineTo(xl - o, Y(yb))
        p_.lineTo(xl, Y(yb))
        c.drawPath(p_, stroke=1, fill=0)
        c.setDash()
        c.setFillColorRGB(*(CRIT if crit else (0.55, 0.6, 0.59)))
        pa = c.beginPath()
        pa.moveTo(xl, Y(yb))
        pa.lineTo(xl - 5, Y(yb - 2.8))
        pa.lineTo(xl - 5, Y(yb + 2.8))
        pa.close()
        c.drawPath(pa, stroke=0, fill=1)
    c.setDash()
    # Knoten
    for n in nodes:
        x = xcol(n.lvl)
        ty = fy + n.row * rowh
        fillc, strokec = KF[n.kind]
        c.setFillColorRGB(*fillc)
        c.setStrokeColorRGB(*(CRIT if n.crit else strokec))
        c.setLineWidth(2.2 if n.crit else 0.9)
        c.roundRect(x, Y(ty + NH), NW, NH, 5, stroke=1, fill=1)
        # Kopfzeile
        c.setFillColorRGB(*(CRIT if n.crit else strokec))
        c.roundRect(x, Y(ty + 13), NW, 13, 5, stroke=0, fill=1)
        c.rect(x, Y(ty + 13), NW, 6, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1)
        c.setFont('Mono', 7)
        c.drawString(x + 5, Y(ty + 9.5), n.id)
        c.setFont('Mono', 5.8)
        c.drawRightString(x + NW - 5 - (0 if not n.tags else 8 + 9 * len(n.tags)), Y(ty + 9.3), KN[n.kind])
        if n.tags:
            tx_ = x + NW - 5
            for t in reversed(n.tags):
                c.setFillColorRGB(1, 1, 1)
                c.roundRect(tx_ - 8, Y(ty + 11), 8, 8.6, 2, stroke=0, fill=1)
                c.setFillColorRGB(*(CRIT if n.crit else strokec))
                c.setFont('Mono', 5.8)
                c.drawCentredString(tx_ - 4, Y(ty + 8.8), str(t))
                tx_ -= 9
        # Name
        c.setFillColorRGB(*INK)
        c.setFont('SansB', 7.6)
        ln = wrap(n.name, 'SansB', 7.6, NW - 10, 6)
        yy = ty + 23
        for l_ in ln:
            c.drawString(x + 5, Y(yy), l_)
            yy += 8.7
        # Fuß
        c.setFont('Sans', 6.8)
        c.setFillColorRGB(*MUTED)
        c.drawString(x + 5, Y(ty + NH - 16), n.owner[:34] if sw(n.owner, 'Sans', 6.8) < NW - 10 else wrap(n.owner, 'Sans', 6.8, NW - 10, 1)[0])
        c.setFont('Mono', 6.4)
        c.setFillColorRGB(*INK)
        tt = n.time + (' *' if n.diff else '')
        c.drawString(x + 5, Y(ty + NH - 5.5), tt if sw(tt, 'Mono', 6.4) < NW - 38 else wrap(tt, 'Mono', 6.4, NW - 38, 1)[0])
        ec = EV[evid(n.src) if n.src not in ('Modell 05d',) else 'ref']
        c.setFillColorRGB(*ec)
        c.circle(x + NW - 28, Y(ty + NH - 7.4), 2.2, stroke=0, fill=1)
        c.setFont('Mono', 5.6)
        c.setFillColorRGB(*MUTED)
        c.drawRightString(x + NW - 4, Y(ty + NH - 5.2), n.src.split('+')[0][:10])
    y = chan0 + max(0, len(longs)) * 7.0 + 8
    # Ergebnisse
    if resrows:
        nv = len(resrows)
        gw = 14.0
        cw = (bw - gw * (nv - 1)) / nv
        for i, rr in enumerate(resrows):
            x = MX + i * (cw + gw)
            c.setFillColorRGB(*CARD)
            c.setStrokeColorRGB(*HAIR)
            c.setLineWidth(0.8)
            c.rect(x, Y(y + 76), cw, 76, stroke=1, fill=1)
            c.setFillColorRGB(*color)
            c.rect(x, Y(y + 76), 3, 76, stroke=0, fill=1)
            c.setFillColorRGB(*INK)
            c.setFont('SansB', 8.4)
            hl = 'V%d · %s' % (i + 1, rr['v']) if nv > 1 or True else rr['v']
            c.drawString(x + 10, Y(y + 12), wrap(hl, 'SansB', 8.4, cw - 16, 1)[0])
            c.setFont('Mono', 6.6)
            c.setFillColorRGB(*MUTED)
            c.drawString(x + 10, Y(y + 25), 'IDEAL (ARBEITSTAGE)')
            c.setFont('Sans', 8)
            c.setFillColorRGB(*INK)
            c.drawString(x + 10, Y(y + 35), wrap(rr['ideal'], 'Sans', 8, cw - 16, 1)[0])
            c.setFont('Mono', 6.6)
            c.setFillColorRGB(*MUTED)
            c.drawString(x + 10, Y(y + 46), 'REALISTISCH (KALENDERTAGE, MIN / NORMAL / MAX)')
            c.setFont('SansB', 8)
            c.setFillColorRGB(*INK)
            c.drawString(x + 10, Y(y + 56), wrap(rr['real'], 'SansB', 8, cw - 16, 1)[0])
            c.setFont('Sans', 7.4)
            c.setFillColorRGB(*MUTED)
            for j, ln in enumerate(wrap(rr['eng'], 'Sans', 7.4, cw - 16, 2)):
                c.drawString(x + 10, Y(y + 66 + j * 8.4), ln)
        y += 76 + 6
    return y - y0, Lv, mr, len(longs)


def est_height(c, p_steck, nodes, variants, resrows):
    byid, Lv, mr = layout(nodes)
    adj, longs = edges_layout(nodes, byid, Lv)
    h = 62
    if p_steck:
        h += p_steck[3] + 6
    if variants:
        x = 0.0
        h += 14
        rows = 1
        bw = W - 2 * MX
        for v in variants:
            tw_ = sw(v, 'Sans', 8.2) + 34 + 14
            if x + tw_ > bw:
                rows += 1
                x = 0
            x += tw_
        h += rows * 16 + 6
    h += 6 + mr * (NH + 22) + 4 + len(longs) * 7.0 + 8
    if resrows:
        h += 76 + 6
    return h


def proc_band_data(p):
    nodes = proc_nodes(p)
    steck = list(measure_steck(None, p, W - 2 * MX))
    steck.append(p.kpis and [(kn, RM.kpi_target(p, tg)) for kn, tg in p.kpis])
    steck = tuple(steck)
    res = []
    for v in p.variants:
        ideal, real, path = results(p.id, v)
        _, ef, _, steps = total(p.id, v, 1, 'real')
        stm = {s.id: s for s in steps}
        prev, best, bd = 0.0, None, -1
        for sid in path:
            dd = ef[sid] - prev
            prev = ef[sid]
            if dd > bd:
                best, bd = sid, dd
        streck = real[1] / ideal[1] if ideal[1] > 0 else 0
        res.append({'v': v, 'ideal': fmtr(*ideal), 'real': fmtr(*real),
                    'eng': 'Streckung %s× · Engpass Schritt %s: %s (%s)' % (dec(streck), best, stm[best].name, fmt(bd))})
    return nodes, steck, res


def chains_page(c, y0):
    """Prozessketten über Prozesse hinweg: Zeilen mit Chips und Pfeilen."""
    Y = lambda y: H - y
    bw = W - 2 * MX
    chains = [
        ('KETTE 1', 'Anbieter gewinnen und aktivieren', ['K1', 'K12', 'K2', 'K6'], 'K1 Kontakt bis Vorregistrierung → K12 Kompatibilität → K2 Onboarding mit Gadget und KYC → K6 erste Auszahlung', []),
        ('KETTE 2', 'Ladevorgang', ['K3', 'K4', 'K6'], 'Fahrer-Onboarding → Reservierung und Ladevorgang → Abrechnung und Auszahlung', [('K5', 'Nichtnutzung'), ('K7', 'Support'), ('K8', 'Schaden'), ('K9', 'Streit, Rückbuchung')]),
        ('KETTE 3', 'Gadget-Lebenszyklus', ['K14', 'K15', 'K2', 'K11', 'K10'], 'Entwicklung und Zulassung → Nachbestellung → Onboarding → Austausch bei Defekt → Rückgabe und Pfand', []),
        ('KETTE 4', 'Partner', ['M5', 'M6', 'M7'], 'Auswahl und Onboarding → Monitoring, Audit, Eskalation → Wechsel und Exit; jeder Partnerschritt in K- und U-Prozessen setzt M5 voraus', []),
        ('KETTE 5', 'Qualitätsregelkreis', ['K7', 'M3', 'M1', 'U9'], 'Prozesse liefern Kennzahlen → M3 → Beschluss in M1/M2 → geänderte Prozesse (U9, Datendatei)', [('M2', 'Planung, Budget'), ('M4', 'Risiko, Compliance'), ('M6', 'Partner-Scorecards')]),
        ('KETTE 6', 'Recht und Zulassung', ['U1', 'U2', 'U3', 'U4', 'K14'], 'Gründung → Marke → Verträge und AGB, Registrierungen → Gadget-Zulassung (Gates N-2, N-3) → Pilotstart', [('K13', 'App-Release'), ('M5', 'Partner')]),
    ]
    y = y0
    cwid, ch_h = 250.0, 78.0
    for kick, title, ids, desc, branches in chains:
        c.setFillColorRGB(*MUTED)
        c.setFont('Mono', 7.6)
        c.drawString(MX, Y(y + 8), kick)
        c.setFillColorRGB(*INK)
        c.setFont('SansB', 15)
        c.drawString(MX + 62, Y(y + 11), title)
        c.setFont('Sans', 8.6)
        c.setFillColorRGB(*MUTED)
        c.drawString(MX + 62 + sw(title, 'SansB', 15) + 20, Y(y + 11), desc)
        y += 24
        x = MX
        for i, pid in enumerate(ids):
            p = PROC[pid]
            col = CL[p.typ]
            c.setFillColorRGB(*CARD)
            c.setStrokeColorRGB(*HAIR)
            c.setLineWidth(0.8)
            c.rect(x, Y(y + ch_h), cwid, ch_h, stroke=1, fill=1)
            c.setFillColorRGB(*col)
            c.rect(x, Y(y + ch_h), 4, ch_h, stroke=0, fill=1)
            c.setFont('SerifI', 24)
            c.drawString(x + 12, Y(y + 25), pid)
            c.setFont('SansB', 8.6)
            c.setFillColorRGB(*INK)
            for j, ln in enumerate(wrap(p.name, 'SansB', 8.6, cwid - 22, 2)):
                c.drawString(x + 12, Y(y + 39 + j * 10), ln)
            ideal, real, path = results(pid, p.variants[0])
            c.setFont('Mono', 6.8)
            c.setFillColorRGB(*MUTED)
            c.drawString(x + 12, Y(y + ch_h - 8), 'REAL. NORMAL ' + fmt(real[1]).split(' (')[0].upper())
            if i < len(ids) - 1:
                ax0, ax1 = x + cwid + 4, x + cwid + 38
                c.setStrokeColorRGB(*MUTED)
                c.setLineWidth(1.1)
                c.line(ax0, Y(y + ch_h / 2), ax1 - 5, Y(y + ch_h / 2))
                c.setFillColorRGB(*MUTED)
                pa = c.beginPath()
                pa.moveTo(ax1, Y(y + ch_h / 2))
                pa.lineTo(ax1 - 6, Y(y + ch_h / 2 - 3.4))
                pa.lineTo(ax1 - 6, Y(y + ch_h / 2 + 3.4))
                pa.close()
                c.drawPath(pa, stroke=0, fill=1)
            x += cwid + 42
        # Abzweigungen
        if branches:
            bx = x + 6
            c.setFont('Mono', 6.6)
            c.setFillColorRGB(*MUTED)
            c.drawString(bx, Y(y + 9), 'ABZWEIGUNGEN / BEZUG')
            by = y + 16
            for pid, lab in branches:
                col = CL[PROC[pid].typ]
                c.setFillColorRGB(*col)
                c.roundRect(bx, Y(by + 14), 30, 14, 3, stroke=0, fill=1)
                c.setFillColorRGB(1, 1, 1)
                c.setFont('Mono', 7.6)
                c.drawCentredString(bx + 15, Y(by + 10), pid)
                c.setFillColorRGB(*INK)
                c.setFont('Sans', 8.6)
                c.drawString(bx + 36, Y(by + 10.5), lab)
                by += 18
        y += ch_h + 34
    return y - y0


def draw_gantt(c, y0):
    """Programm-Netzplan als Zeitdiagramm (normal, realistisch) mit Abhängigkeiten; liefert Höhe."""
    from datetime import date, timedelta
    Y = lambda y: H - y
    bw = W - 2 * MX
    ef, es, efs, path = programm(1, 'real')
    mn = programm(0, 'real')[0]
    mx = programm(2, 'real')[0]
    c.setFillColorRGB(*CL['Netz'])
    c.setFont('SerifI', 40)
    c.drawString(MX, Y(y0 + 36), 'Netz')
    c.setFillColorRGB(*INK)
    c.setFont('SansB', 17)
    c.drawString(MX + 84, Y(y0 + 22), 'Programm-Netzplan bis zum Pilotstart (Aufbaujahr)')
    c.setFillColorRGB(*MUTED)
    c.setFont('Mono', 7.6)
    c.drawString(MX + 84, Y(y0 + 38), 'KNOTEN A BIS P  ·  PROZESSE DES AUFBAUS MIT ABHÄNGIGKEITEN  ·  REALISTISCH, NORMAL  ·  BEGINN 01.12.2026 (ANNAHME A-22)')
    c.drawRightString(MX + bw, Y(y0 + 22), '%d KNOTEN' % len(PROGRAMM))
    c.setStrokeColorRGB(*CL['Netz'])
    c.setLineWidth(1.6)
    c.line(MX, Y(y0 + 48), MX + bw, Y(y0 + 48))
    x0, x1 = MX + 700, MX + bw - 30
    horizon = ef * 1.04
    X = lambda d_: x0 + d_ / horizon * (x1 - x0)
    top = y0 + 88
    RH = 38.0
    start = date(2026, 12, 1)
    m = 0
    while True:
        dt = date(start.year + (start.month - 1 + m) // 12, (start.month - 1 + m) % 12 + 1, 1)
        dd = (dt - start).days
        if dd > horizon:
            break
        if m % 2 == 0:
            c.setStrokeColorRGB(*HAIR)
            c.setLineWidth(0.6)
            c.line(X(dd), Y(top - 12), X(dd), Y(top + len(PROGRAMM) * RH + 4))
            c.setFillColorRGB(*MUTED)
            c.setFont('Mono', 7)
            c.drawCentredString(X(dd), Y(top - 18), ['JAN', 'FEB', 'MÄR', 'APR', 'MAI', 'JUN', 'JUL', 'AUG', 'SEP', 'OKT', 'NOV', 'DEZ'][dt.month - 1] + ' ' + str(dt.year))
        m += 1
    row = {n[0]: i for i, n in enumerate(PROGRAMM)}
    ym = lambda nid: top + row[nid] * RH + RH / 2.0
    # Abhängigkeiten zuerst
    for nid, name, pid, var, subset, preds in PROGRAMM:
        for pr in preds:
            crit = nid in path and pr in path
            c.setStrokeColorRGB(*(CRIT if crit else (0.5, 0.55, 0.54)))
            c.setLineWidth(1.4 if crit else 0.7)
            xa = X(efs[pr])
            xb = X(es[nid])
            pth = c.beginPath()
            pth.moveTo(xa, Y(ym(pr)))
            pth.lineTo(xb - 7, Y(ym(pr)))
            pth.lineTo(xb - 7, Y(ym(nid)))
            pth.lineTo(xb, Y(ym(nid)))
            c.drawPath(pth, stroke=1, fill=0)
    for nid, name, pid, var, subset, preds in PROGRAMM:
        crit = nid in path
        cls = CL.get(PROC[pid].typ, CL['Netz']) if pid else MUTED
        y = top + row[nid] * RH
        c.setFillColorRGB(*(CRIT if crit else cls))
        c.setFont('SerifI', 20)
        c.drawString(MX, Y(y + 25), nid)
        c.setFillColorRGB(*INK)
        c.setFont('Sans', 8.6)
        t = wrap(name, 'Sans', 8.6, 640, 1)[0]
        c.drawString(MX + 26, Y(y + 24), t)
        if efs[nid] > es[nid]:
            c.setFillColorRGB(*(CRIT if crit else cls))
            c.rect(X(es[nid]), Y(y + RH - 8), max(X(efs[nid]) - X(es[nid]), 2), RH - 16, stroke=0, fill=1)
            c.setFillColorRGB(*INK)
            c.setFont('Mono', 7.4)
            c.drawString(X(efs[nid]) + 6, Y(y + 23.5), fmt(efs[nid] - es[nid]).split(' (')[0])
        else:
            c.setFillColorRGB(*CRIT)
            pa = c.beginPath()
            pa.moveTo(X(es[nid]), Y(y + 8))
            pa.lineTo(X(es[nid]) + 12, Y(y + RH / 2))
            pa.lineTo(X(es[nid]), Y(y + RH - 8))
            pa.close()
            c.drawPath(pa, stroke=0, fill=1)
            c.setFillColorRGB(*INK)
            c.setFont('Mono', 7.4)
            c.drawString(X(es[nid]) + 18, Y(y + 23.5), 'Pilotstart')
    for dd, lab in [(mn, 'minimal'), (ef, 'normal')]:
        c.setStrokeColorRGB(0.35, 0.4, 0.4)
        c.setDash(3, 3)
        c.setLineWidth(0.9)
        c.line(X(dd), Y(top - 12), X(dd), Y(top + len(PROGRAMM) * RH + 14))
        c.setDash()
        c.setFont('Mono', 7.4)
        c.setFillColorRGB(*INK)
        c.drawCentredString(X(dd), Y(top + len(PROGRAMM) * RH + 26), '%s: %s' % (lab, fmt(dd).split(' (')[0]))
    yb = top + len(PROGRAMM) * RH + 52
    c.setFillColorRGB(*INK)
    c.setFont('SansB', 11)
    c.drawString(MX, Y(yb + 6), 'Ergebnis: Pilotstart nach %s (normal), %s (minimal), %s (maximal, außerhalb des Diagramms) ab Aufbaubeginn.' % (fmt(ef), fmt(mn), fmt(mx)))
    c.setFont('Sans', 10)
    c.setFillColorRGB(*MUTED)
    c.drawString(MX, Y(yb + 24), 'Kritischer Pfad (rot): C → D → O → P: Gadget-Konzept und Eichamt-Auskunft, Entwicklung bis Erstserie, Onboarding der ersten Anbieter. Zeiten sind überwiegend Annahmen (siehe kapitel/05d).')
    return yb + 30 - y0


def main():
    global H
    import io
    ONLY = int(os.environ.get('ONLY', '0'))
    outp = os.environ.get('OUTPATH', OUT)
    pro = [(p, proc_band_data(p)) for p in P]
    bands = []
    cv_probe = None
    for p, (nodes, steck, res) in pro:
        h = est_height(None, steck, nodes, p.variants, res)
        bands.append({'kind': 'proc', 'p': p, 'nodes': nodes, 'steck': steck, 'res': res, 'h': h + 56})
    netz = netz_nodes()
    netz_h = est_height(None, None, netz, [], None) + 70 + 56
    # Paginierung: Seite 1 Deckblatt, Seite 2 Ketten + Netzplan, ab Seite 3 Prozesse
    PT, PB = 118.0, 80.0
    pages = []
    cur, ch = [], 0.0
    for b in bands:
        if ch + b['h'] > H - PT - PB and cur:
            pages.append(cur)
            cur, ch = [], 0.0
        cur.append(b)
        ch += b['h']
    if cur:
        pages.append(cur)
    total_pages = 2 + len(pages)
    pageof = {}
    for i, pg in enumerate(pages):
        for b in pg:
            pageof[b['p'].id] = 3 + i
    H_FULL = H
    H_COVER = 1560.0
    real = canvas.Canvas(outp, pagesize=(W, H_COVER))
    real.setTitle('WallShare: Prozessketten (Entwurf 2026-11-23)')
    real.setAuthor('Businessplan-Gruppe')
    real.setSubject('Alle Prozesse mit Ablauf, Varianten, Durchlaufzeiten')
    dummy = canvas.Canvas(io.BytesIO(), pagesize=(W, H_FULL))
    keep = lambda n: ONLY == 0 or ONLY == n
    state = {'c': real if keep(1) else dummy}
    H = H_COVER
    c = state['c']
    Y = lambda y: H - y

    def newpage(n, hh=None):
        nonlocal c
        global H
        c.showPage()
        H = hh if hh else H_FULL
        c = real if keep(n) else dummy
        c.setPageSize((W, H))

    def frame(n, kick):
        c.setFillColorRGB(*BG)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColorRGB(*MUTED)
        c.setFont('Mono', 8)
        c.drawString(MX, Y(52), 'WALLSHARE  ·  PROZESSKETTEN  ·  ENTWURF 2026-11-23')
        c.drawRightString(W - MX, Y(52), kick)
        c.setStrokeColorRGB(*HAIR)
        c.setLineWidth(0.8)
        c.line(MX, Y(64), W - MX, Y(64))
        c.line(MX, Y(H - 50), W - MX, Y(H - 50))
        c.setFont('Mono', 7.4)
        c.drawString(MX, Y(H - 36), 'QUELLE: finanzen/durchlaufzeit_daten.py  ·  ZEITEN ÜBERWIEGEND ANNAHMEN A-27 BIS A-37, KEINE PROGNOSE')
        c.drawRightString(W - MX, Y(H - 36), 'SEITE %d / %d' % (n, total_pages))

    # ---------------- Seite 1: Deckblatt
    frame(1, 'DECKBLATT')
    c.setFillColorRGB(*INK)
    c.setFont('Serif', 150)
    c.drawString(MX, Y(300), 'Prozessketten')
    c.setFont('Sans', 26)
    c.setFillColorRGB(*MUTED)
    c.drawString(MX + 4, Y(350), 'Alle Prozesse des Unternehmens: Ablauf, Varianten, Zeiten, Partner, Qualität')
    nst = sum(len(p.steps) for p in P)
    nvar = sum(len(p.variants) for p in P)
    stats = [(str(len(P)), 'Prozesse'), (str(nvar), 'Varianten (Wege)'), (str(nst), 'Schritte'), ('3', 'Prozessklassen'), ('6', 'Ketten über Prozesse'), (dec(programm(1, 'real')[0] / 30.4), 'Monate bis Pilotstart (normal)')]
    x = MX
    for big, lab in stats:
        c.setFillColorRGB(*INK)
        c.setFont('SerifI', 78)
        c.drawString(x, Y(520), big)
        c.setFont('Mono', 9.4)
        c.setFillColorRGB(*MUTED)
        c.drawString(x + 2, Y(548), lab.upper())
        x += 380
    c.setStrokeColorRGB(*HAIR)
    c.line(MX, Y(590), W - MX, Y(590))
    # Legende
    c.setFillColorRGB(*MUTED)
    c.setFont('Mono', 8.6)
    c.drawString(MX, Y(640), 'LESEHILFE')
    lx, ly = MX, 668
    for k in 'ieacr':
        fillc, strokec = KF[k]
        c.setFillColorRGB(*fillc)
        c.setStrokeColorRGB(*strokec)
        c.setLineWidth(1)
        c.roundRect(lx, Y(ly + 34), 100, 34, 4, stroke=1, fill=1)
        c.setFillColorRGB(*strokec)
        c.setFont('Mono', 7.6)
        c.drawString(lx + 8, Y(ly + 14), KN[k])
        c.setFillColorRGB(*INK)
        c.setFont('Sans', 9)
        desc = {'i': 'Arbeit des Teams in Stunden', 'e': 'Partner, Behörde in Arbeitstagen', 'a': 'Echtzeit, Stunden oder Minuten', 'c': 'Frist oder Wartezeit in Kalendertagen', 'r': 'Dauer eines anderen Prozesses'}[k]
        c.drawString(lx + 108, Y(ly + 21), desc)
        lx += 330
    ly += 54
    c.setStrokeColorRGB(*CRIT)
    c.setLineWidth(2.4)
    c.roundRect(MX, Y(ly + 28), 100, 28, 4, stroke=1, fill=0)
    c.setFillColorRGB(*INK)
    c.setFont('Sans', 9)
    c.drawString(MX + 108, Y(ly + 17), 'roter Rahmen und rote Linie: kritischer Pfad der Variante V1 (realistisch, normal)')
    c.setFillColorRGB(*MUTED)
    c.setFont('Mono', 7.6)
    c.drawString(MX + 700, Y(ly + 17), '1 2 3 = nur in diesen Varianten  ·  gestrichelt = Verbindung über mehrere Stufen  ·  * = Zeit je Variante verschieden')
    ly += 44
    ex = MX
    for k, lab in [('Q', 'Q belegt (Quelle)'), ('S', 'S sekundär'), ('B', 'B Beschluss/Repo'), ('A', 'A Annahme (A-27 bis A-37)')]:
        c.setFillColorRGB(*EV[k])
        c.circle(ex + 5, Y(ly + 5), 4.4, stroke=0, fill=1)
        c.setFillColorRGB(*INK)
        c.setFont('Sans', 9)
        c.drawString(ex + 16, Y(ly + 8.4), lab)
        ex += 250
    ly += 20
    c.setFont('Sans', 9)
    c.setFillColorRGB(*MUTED)
    c.drawString(MX, Y(ly + 10), 'Zeitangaben je Schritt: minimal / normal / maximal (h = Personenstunden bzw. Stunden, AT = Arbeitstage, KT = Kalendertage). Ideal = Vollzeit ohne Teamengpass, realistisch = mit Teamverfügbarkeit 10 / 7,5 / 5 Stunden je Woche (A-28).')
    # Inhaltsverzeichnis
    ly += 70
    c.setFillColorRGB(*MUTED)
    c.setFont('Mono', 8.6)
    c.drawString(MX, Y(ly), 'INHALT')
    ly += 22
    entries = [('S. 2', 'KET', 'Prozessketten über Prozesse hinweg und Programm-Netzplan bis zum Pilotstart', None)]
    colw = (W - 2 * MX) / 3.0
    items = [('2', '—', 'Ketten und Netzplan', CL['Netz'])] + [(str(pageof[p.id]), p.id, p.name, CL[p.typ]) for p in P]
    per = (len(items) + 2) // 3
    for i, (pg, pid, nm, col) in enumerate(items):
        cx_ = MX + (i // per) * colw
        cy_ = ly + (i % per) * 24
        c.setFillColorRGB(*col)
        c.setFont('SerifI', 16)
        c.drawString(cx_, Y(cy_ + 12), pid)
        c.setFillColorRGB(*INK)
        c.setFont('Sans', 10)
        t = wrap(nm, 'Sans', 10, colw - 150, 1)[0]
        c.drawString(cx_ + 44, Y(cy_ + 12), t)
        c.setFillColorRGB(*MUTED)
        c.setFont('Mono', 8.6)
        c.drawRightString(cx_ + colw - 60, Y(cy_ + 12), 'S. ' + pg)
    ly += per * 24 + 40
    # Partner
    c.setFillColorRGB(*MUTED)
    c.setFont('Mono', 8.6)
    c.drawString(MX, Y(ly), 'PARTNER IN DEN PROZESSEN  (Einbindung und Standards: kapitel/05e)')
    ly += 20
    pgroups = [('Technik', 'Agentur und Hosting, Entwicklungsdienstleister Gadget, Fertiger, Prüfstellen und Eichbehörde, App-Stores'),
               ('Abwicklung', 'Zahlungsdienstleister, Fulfillment, Paketdienst, Versicherer'),
               ('Vertrieb und Service', 'Wallbox-Hersteller, Elektriker und Installateure, PV-Installateure, Stadtwerke, Hausverwaltungen'),
               ('Beratung und Ämter', 'Kanzlei, Steuerberatung, Datenschutz-Auftragsverarbeiter, Notar, Bank, Ämter, Förderstellen, Investoren')]
    for g, t in pgroups:
        c.setFillColorRGB(*INK)
        c.setFont('SansB', 10)
        c.drawString(MX, Y(ly + 10), g)
        c.setFont('Sans', 10)
        c.drawString(MX + 170, Y(ly + 10), t)
        ly += 22

    # ---------------- Seite 2: Ketten und Netzplan
    newpage(2, 1930.0)
    frame(2, 'KETTEN ÜBER PROZESSE HINWEG')
    c.setFillColorRGB(*INK)
    c.setFont('Serif', 54)
    c.drawString(MX, Y(130), 'Ketten über Prozesse hinweg')
    c.setFont('Sans', 12)
    c.setFillColorRGB(*MUTED)
    c.drawString(MX + 2, Y(158), 'Sechs Prozessketten; die Kästen nennen die realistische Durchlaufzeit (normal, erste Variante). Details je Prozess ab Seite 3.')
    used = chains_page(c, 200)
    y = 200 + used + 20
    c.setStrokeColorRGB(*HAIR)
    c.line(MX, Y(y), W - MX, Y(y))
    y += 20
    draw_gantt(c, y)

    # ---------------- ab Seite 3: Prozesse untereinander
    for i, pg in enumerate(pages):
        newpage(3 + i, PT + sum(b['h'] for b in pg) + PB)
        frame(3 + i, 'PROZESSE ' + pg[0]['p'].id + ' BIS ' + pg[-1]['p'].id)
        y = PT
        for b in pg:
            p = b['p']
            sub = '%s  ·  %s  ·  VERANTWORTLICH: %s' % (p.typ.upper(), p.phase.upper(), p.verantw.upper())
            right = '%d SCHRITTE  ·  %d VARIANTE%s' % (len(p.steps), len(p.variants), '' if len(p.variants) == 1 else 'N')
            hh, _, _, _ = draw_band(c, y, p.typ, p.id, p.name, sub, right, b['steck'], b['nodes'], p.variants, b['res'], CL[p.typ])
            y += hh + 56
    c.showPage()
    real.save()
    print('PDF:', outp, 'Seiten:', total_pages)


if __name__ == '__main__':
    main()
