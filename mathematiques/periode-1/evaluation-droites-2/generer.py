# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
# Les figures sont tracées avec des angles exacts : l'élève peut vérifier avec l'équerre et la règle sur la feuille imprimée.
import sys, os, re, math, itertools
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.boxes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px 12px; }
.fbox { border: 1.3px solid #888; border-radius: 6px; padding: 4px 6px 6px; break-inside: avoid; }
.fbox svg { display: block; width: 100%; height: auto; }
.fbox .q { display: flex; justify-content: center; gap: 14px; font-size: 10.5pt; margin-top: 2px; }
.fig { border: 1.3px solid #888; border-radius: 6px; padding: 4px; margin: 4px 0 6px; }
.fig svg { display: block; width: 100%; height: auto; }
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 4px 8px; }
table.grid th { background: #eee; font-size: 10pt; }
table.grid td.c, table.grid th.c { width: 110px; text-align: center; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 16px; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=2): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'
RED = "#c0392b"
_ids = itertools.count()

def d(a): r = math.radians(a); return (math.cos(r), -math.sin(r))
def svg(w, h, body):
    cid = f"c{next(_ids)}"
    return (f'<svg viewBox="0 0 {w} {h}"><defs><clipPath id="{cid}"><rect x="4" y="4" width="{w-8}" height="{h-8}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{body[0]}</g>{body[1]}</svg>')
def line(p, a, color="#111", w=1.6, L=2000):
    u = d(a); return f'<line x1="{p[0]-u[0]*L:.2f}" y1="{p[1]-u[1]*L:.2f}" x2="{p[0]+u[0]*L:.2f}" y2="{p[1]+u[1]*L:.2f}" stroke="{color}" stroke-width="{w}"/>'
def label(p, a, t, k, color="#111", off=12):
    u = d(a); n = (-u[1], u[0])
    x, y = p[0] + u[0] * k + n[0] * off, p[1] + u[1] * k + n[1] * off
    return f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="14" font-style="italic" fill="{color}">({t})</text>'
def point(p, name, color="#111", dx=10, dy=-8):
    x, y = p; s = 5
    return (f'<line x1="{x-s}" y1="{y-s}" x2="{x+s}" y2="{y+s}" stroke="{color}" stroke-width="2"/><line x1="{x-s}" y1="{y+s}" x2="{x+s}" y2="{y-s}" stroke="{color}" stroke-width="2"/>'
            f'<text x="{x+dx}" y="{y+dy}" font-size="15" font-weight="700" fill="{color}">{name}</text>')
def square(p, a1, a2, color=RED, s=9):
    u, v = d(a1), d(a2)
    q1 = (p[0] + u[0] * s, p[1] + u[1] * s); q2 = (q1[0] + v[0] * s, q1[1] + v[1] * s); q3 = (p[0] + v[0] * s, p[1] + v[1] * s)
    return f'<polyline points="{q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} {q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="{color}" stroke-width="1.6"/>'
def foot(p, q, a):
    """Projection du point q sur la droite passant par p d'angle a."""
    u = d(a); t = (q[0] - p[0]) * u[0] + (q[1] - p[1]) * u[1]; return (p[0] + u[0] * t, p[1] + u[1] * t)

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation de géométrie · Droites perpendiculaires et parallèles</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10pt;line-height:1.3} .ex{margin-top:7px} .fbox svg{max-height:26mm} .fig svg{max-height:52mm}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Mathématiques · Espace et géométrie · Droites perpendiculaires et parallèles (pages 122 et 124) · Évaluation 2</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de géométrie"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    if not K:
        h.append('<p style="margin:6px 0 0;font-weight:700">Matériel : un crayon bien taillé, une règle et une équerre.</p>')
    comps = [("Je connais le vocabulaire : perpendiculaires, parallèles, sécantes, angle droit.", "1 · 7", "4"),
             ("Je reconnais des droites perpendiculaires avec l’équerre.", "2", "3"),
             ("Je reconnais des droites parallèles avec la règle et l’équerre.", "3", "3"),
             ("Je reconnais des droites perpendiculaires et parallèles dans une figure.", "4", "3"),
             ("Je trace une droite perpendiculaire à une droite donnée.", "5", "3"),
             ("Je trace une droite parallèle à une droite donnée.", "6", "3"),
             ("J’explique et je justifie.", "8", "1")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    # 1 vocabulaire
    h.append('<section class="ex"><h2><span class="n">1</span>Le vocabulaire<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Complète avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">perpendiculaires · parallèles · sécantes · angle droit · gabarit · 4 · règle · même écartement</div>')
    h.append('<ol class="alpha">'
             f'<li><span>a)</span><span>Deux droites qui se coupent sont {B("sécantes", K)}.</span></li>'
             f'<li><span>b)</span><span>Deux droites qui se coupent en formant un angle droit sont {B("perpendiculaires", K)}.</span></li>'
             f'<li><span>c)</span><span>Deux droites perpendiculaires forment {B("4", K, "s")} angles droits.</span></li>'
             f'<li><span>d)</span><span>Pour vérifier un {B("angle droit", K)}, on utilise l’équerre ou un {B("gabarit", K)}.</span></li>'
             f'<li><span>e)</span><span>Deux droites qui ne se coupent jamais sont {B("parallèles", K)} : elles gardent toujours le {B("même écartement", K)}.</span></li>'
             f'<li><span>f)</span><span>Pour vérifier que deux droites sont parallèles, on fait glisser l’équerre le long de la {B("règle", K)}.</span></li></ol></section>')

    # 2 perpendiculaires ?
    h.append('<section class="ex"><h2><span class="n">2</span>Sont-elles perpendiculaires ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Vérifie avec ton équerre, puis coche oui ou non.' + pts(K, "0,5 point par figure") + '</p>')
    perp = [(20, 96), (-10, 90), (50, 84), (5, 90), (75, 105), (-35, 90)]
    cells = []
    for i, (a, delta) in enumerate(perp):
        c = (90, 62); b = a + delta; ok = delta == 90
        g = line(c, a) + line(c, b) + (square(c, a, b) if (K and ok) else "")
        lab = label(c, a, "a", 62) + label(c, b, "b", 44)
        cells.append(f'<div class="fbox"><b>{"ABCDEF"[i]}</b>{svg(180, 124, (g, lab))}'
                     f'<div class="q"><span>{box(K, ok)} oui</span><span>{box(K, not ok)} non</span></div></div>')
    h.append('<div class="boxes">' + "".join(cells) + '</div>')
    if K: h.append('<p class="bareme">Perpendiculaires : B, D, F. Les angles des figures A, C et E sont de 96°, 84° et 105° : l’équerre montre que l’angle n’est pas droit.</p>')
    h.append('</section>')

    # 3 parallèles ?
    h.append('<section class="ex"><h2><span class="n">3</span>Sont-elles parallèles ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Vérifie avec ta règle et ton équerre, puis coche oui ou non.' + pts(K, "0,5 point par figure") + '</p>')
    par = [(-5, 6), (30, 0), (-60, 0), (12, -5), (45, 7), (0, 0)]
    cells = []
    for i, (a, eps) in enumerate(par):
        c = (90, 62); u = d(a); n = (-u[1], u[0]); off = 22
        p1 = (c[0] + n[0] * off, c[1] + n[1] * off); p2 = (c[0] - n[0] * off, c[1] - n[1] * off)
        g = line(p1, a) + line(p2, a + eps)
        lab = label(p1, a, "c", 62, off=-12) + label(p2, a + eps, "d", -62, off=12)
        cells.append(f'<div class="fbox"><b>{"GHIJKL"[i]}</b>{svg(180, 124, (g, lab))}'
                     f'<div class="q"><span>{box(K, eps == 0)} oui</span><span>{box(K, eps != 0)} non</span></div></div>')
    h.append('<div class="boxes">' + "".join(cells) + '</div>')
    if K: h.append('<p class="bareme">Parallèles : H, I, L. Dans G, J et K, l’écartement change (les droites se couperaient si on les prolongeait).</p>')
    h.append('</section>')

    # 4 figure
    h.append('<section class="ex"><h2><span class="n">4</span>Observe la figure<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Utilise tes instruments, puis coche la bonne case pour chaque paire de droites.' + pts(K, "0,5 point par ligne") + '</p>')
    A1 = 6; A4 = -40
    P1 = (300, 60); P2 = (300, 170); P3 = (520, 120); P4 = (130, 120); P5 = (250, 120)
    g = line(P1, A1) + line(foot(P1, P2, A1 + 90), A1) if False else ""
    # d2 parallèle à d1 : décalée selon la normale
    n1 = (-d(A1)[1], d(A1)[0])
    Q2 = (P1[0] + n1[0] * 95, P1[1] + n1[1] * 95)
    g = line(P1, A1) + line(Q2, A1) + line(P3, A1 + 90) + line(P4, A4) + line(P5, A4)
    lab = (label(P1, A1, "d1", 80, off=-12) + label(Q2, A1, "d2", -120, off=14) + label(P3, A1 + 90, "d3", -100, off=14)
           + label(P4, A4, "d4", -90, off=-14) + label(P5, A4, "d5", 150, off=-14))
    h.append(f'<div class="fig">{svg(640, 240, (g, lab))}</div>')
    pairs = [("(d2) et (d3)", 0), ("(d4) et (d5)", 1), ("(d1) et (d4)", 2), ("(d1) et (d2)", 1), ("(d3) et (d1)", 0), ("(d2) et (d5)", 2)]
    h.append('<table class="grid"><tr><th style="text-align:left">Les droites…</th><th class="c">perpendiculaires</th><th class="c">parallèles</th><th class="c">ni l’un ni l’autre</th></tr>' +
             "".join(f'<tr><td>{p}</td>' + "".join(f'<td class="c">{box(K, j == k)}</td>' for j in range(3)) + '</tr>' for p, k in pairs) + '</table>')
    if K: h.append('<p class="bareme">(d1) et (d2) sont toutes les deux perpendiculaires à (d3) : elles sont donc parallèles (règle de la leçon).</p>')
    h.append('</section>')

    # 5 tracer perpendiculaire
    h.append('<section class="ex"><h2><span class="n">5</span>Tracer des droites perpendiculaires<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Avec ta règle et ton équerre :' + pts(K, "1,5 point par tracé : 1 point pour l’angle droit, 0,5 point pour le passage par le point") + '</p>')
    h.append('<div class="two">')
    a = -18; Pa = (160, 110); A = Pa
    g = line(Pa, a) + (line(A, a + 90, RED, 1.8) + square(A, a, a + 90) if K else "")
    lab = label(Pa, a, "d", -130, off=-14) + point(A, "A", dx=-4, dy=24)
    h.append(f'<div><p style="margin:0 0 4px">a) Trace la droite perpendiculaire à <i>(d)</i> qui passe par le point A.</p><div class="fig">{svg(320, 220, (g, lab))}</div></div>')
    e = 30; Pe = (160, 140); Bp = (110, 60)
    F = foot(Pe, Bp, e)
    g = line(Pe, e) + (line(Bp, e + 90, RED, 1.8) + square(F, e, e + 90) if K else "")
    lab = label(Pe, e, "e", 120, off=14) + point(Bp, "B")
    h.append(f'<div><p style="margin:0 0 4px">b) Trace la droite perpendiculaire à <i>(e)</i> qui passe par le point B.</p><div class="fig">{svg(320, 220, (g, lab))}</div></div>')
    h.append('</div></section>')

    # 6 tracer parallèle
    h.append('<section class="ex"><h2><span class="n">6</span>Tracer une droite parallèle<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Suis les étapes de la leçon.' + pts(K, "1 point par étape") + '</p>')
    h.append('<div class="two"><div><ol class="alpha">'
             '<li><span>a)</span><span>Trace la droite <i>(d1)</i> perpendiculaire à la droite <i>(f)</i> qui passe par le point C.</span></li>'
             '<li><span>b)</span><span>Trace la droite <i>(d2)</i> perpendiculaire à la droite <i>(d1)</i> qui passe par le point C.</span></li>'
             f'<li><span>c)</span><span>Que peux-tu dire des droites <i>(f)</i> et <i>(d2)</i> ? Elles sont {B("parallèles", K)}.</span></li></ol>')
    if K: h.append('<p class="bareme">Car (f) et (d2) sont toutes les deux perpendiculaires à (d1).</p>')
    f_ = -12; Pf = (160, 150); C = (120, 60); Fc = foot(Pf, C, f_)
    g = line(Pf, f_)
    if K:
        g += line(C, f_ + 90, RED, 1.8) + square(Fc, f_, f_ + 90) + line(C, f_, "#2a5bd7", 1.8) + square(C, f_, f_ - 90, "#2a5bd7")
    lab = label(Pf, f_, "f", 130, off=-14) + point(C, "C", dx=8, dy=-10)
    if K: lab += label(C, f_ + 90, "d1", -80, RED, off=14) + label(C, f_, "d2", 120, "#2a5bd7", off=-14)
    h.append(f'</div><div class="fig">{svg(320, 230, (g, lab))}</div></div></section>')

    # 7 VF
    h.append('<section class="ex"><h2><span class="n">7</span>Vrai ou faux ?<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Coche la bonne case.' + pts(K, "0,5 point par ligne") + '</p>')
    vf = [("Deux droites parallèles ne sont jamais sécantes.", True, ""),
          ("Pour vérifier un angle droit, on utilise seulement la règle.", False, "On utilise l’équerre (ou un gabarit)."),
          ("Deux droites perpendiculaires sont aussi sécantes.", True, "Elles se coupent en formant un angle droit."),
          ("Si (a) est perpendiculaire à (b) et (c) est perpendiculaire à (b), alors (a) et (c) sont perpendiculaires.", False, "(a) et (c) sont parallèles.")]
    h.append('<table class="vf"><tr><th style="text-align:left">Affirmation</th><th class="c">Vrai</th><th class="c">Faux</th></tr>' +
             "".join(f'<tr><td>{t}{f"<br><span class=bareme>{w}</span>" if (K and w) else ""}</td><td class="c">{box(K, v)}</td><td class="c">{box(K, not v)}</td></tr>' for t, v, w in vf) + '</table></section>')

    # 8 justifier
    h.append('<section class="ex"><h2><span class="n">8</span>Explique<span class="pts">… / 1</span></h2>')
    P = (300, 80)
    g = line(P, 0) + line((300, 80), 87)
    lab = label(P, 0, "g", -250, off=-12) + label(P, 87, "h", 60, off=14)
    h.append(f'<div class="fig" style="max-width:150mm;margin:4px auto">{svg(600, 160, (g, lab))}</div>')
    h.append('<p class="consigne">Léna dit : « Les droites <i>(g)</i> et <i>(h)</i> sont perpendiculaires, car elles se coupent. » A-t-elle raison ? Explique comment vérifier.' + pts(K, "0,25 point pour « non », 0,75 point pour l’explication") + '</p>')
    h.append(ans(K, "Non. Il ne suffit pas que les droites se coupent (elles sont seulement sécantes) : il faut qu’elles forment un angle droit. On vérifie avec l’équerre : ici l’angle n’est pas droit (il mesure 87°), donc elles ne sont pas perpendiculaires."))
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Pour les tracés, accepter un petit écart (1 à 2 mm). Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        h.append('<p class="foot">Relis bien tes réponses avant de rendre ta copie. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
