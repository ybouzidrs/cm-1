# Évaluation : axes de symétrie (p. 126) et décrire / reproduire des figures (p. 134).
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
# Les réponses « axe ou pas » sont calculées par réflexion exacte des sommets ; quadrillages et construction sont en millimètres réels.
import sys, os, re, math
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.boxes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px 12px; }
.fbox { border: 1.3px solid #888; border-radius: 6px; padding: 4px 6px 6px; break-inside: avoid; }
.fbox svg { display: block; width: 100%; height: auto; }
.fbox .q { display: flex; justify-content: center; gap: 14px; font-size: 10.5pt; margin-top: 2px; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 16px; align-items: start; }
.mm { display: block; margin: 4px auto; }
.fig { border: 1.3px solid #888; border-radius: 6px; padding: 4px; }
.fig svg { display: block; width: 100%; height: auto; }
"""
RED, BLUE = "#c0392b", "#2a5bd7"
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=2): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'

# ---------- géométrie ----------
def refl(x, p, ang):
    u = (math.cos(ang), math.sin(ang)); v = (x[0] - p[0], x[1] - p[1]); k = v[0] * u[0] + v[1] * u[1]
    return (p[0] + 2 * k * u[0] - v[0], p[1] + 2 * k * u[1] - v[1])
def same_set(A, Bs, eps=0.01):
    return len(A) == len(Bs) and all(any(abs(a[0] - b[0]) < eps and abs(a[1] - b[1]) < eps for b in Bs) for a in A)
def is_axis(poly, p, ang): return same_set([refl(x, p, ang) for x in poly], poly)
def axes_of(poly):
    c = (sum(x for x, _ in poly) / len(poly), sum(y for _, y in poly) / len(poly))
    return c, [a / 2 for a in range(360) if is_axis(poly, c, math.radians(a / 2))]
def mv(poly, dx, dy): return [(x + dx, y + dy) for x, y in poly]
def P(poly, fill="#e9e9e9", stroke="#111", w=1.8):
    return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'
def L(p, ang, color=BLUE, w=1.8, Lg=400):
    u = (math.cos(ang), math.sin(ang))
    return f'<line x1="{p[0]-u[0]*Lg:.2f}" y1="{p[1]-u[1]*Lg:.2f}" x2="{p[0]+u[0]*Lg:.2f}" y2="{p[1]+u[1]*Lg:.2f}" stroke="{color}" stroke-width="{w}"/>'
_c = [0]
def SVG(w, h, inner, over=""):
    _c[0] += 1; cid = f"k{_c[0]}"
    return (f'<svg viewBox="0 0 {w} {h}"><defs><clipPath id="{cid}"><rect x="3" y="3" width="{w-6}" height="{h-6}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{inner}</g>{over}</svg>')
def tick(a, b, n=1, s=5):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy)
    ux, uy = dx / l, dy / l; nx, ny = -uy, ux; out = ""
    for i in range(n):
        o = (i - (n - 1) / 2) * 3.5
        cx, cy = mx + ux * o, my + uy * o
        out += f'<line x1="{cx-nx*s:.1f}" y1="{cy-ny*s:.1f}" x2="{cx+nx*s:.1f}" y2="{cy+ny*s:.1f}" stroke="{RED}" stroke-width="1.4"/>'
    return out
def rangle(p, a, b, s=7):
    def u(q): l = math.hypot(q[0] - p[0], q[1] - p[1]); return ((q[0] - p[0]) / l, (q[1] - p[1]) / l)
    ua, ub = u(a), u(b)
    q1 = (p[0] + ua[0] * s, p[1] + ua[1] * s); q3 = (p[0] + ub[0] * s, p[1] + ub[1] * s); q2 = (q1[0] + ub[0] * s, q1[1] + ub[1] * s)
    return f'<polyline points="{q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} {q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="{RED}" stroke-width="1.3"/>'
def T(x, y, t, size=14, anchor="middle", color="#111", w="700"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{color}">{t}</text>'
def grid_mm(cols, rows, sq=5):
    W, H = cols * sq, rows * sq
    g = "".join(f'<line x1="{i*sq}" y1="0" x2="{i*sq}" y2="{H}" stroke="#bbb" stroke-width="0.2"/>' for i in range(cols + 1))
    g += "".join(f'<line x1="0" y1="{j*sq}" x2="{W}" y2="{j*sq}" stroke="#bbb" stroke-width="0.2"/>' for j in range(rows + 1))
    return W, H, g
def pl(pts_, sq, color="#111", w=0.6):
    return f'<polyline points="{" ".join(f"{x*sq},{y*sq}" for x, y in pts_)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation de géométrie · Symétrie et figures</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10pt;line-height:1.3} .ex{margin-top:7px} .fbox svg{max-height:27mm}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Mathématiques · Espace et géométrie · Axes de symétrie (p. 126) · Décrire et reproduire des figures (p. 134)</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de géométrie"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    if not K: h.append('<p style="margin:6px 0 0;font-weight:700">Matériel : crayon bien taillé, règle, équerre et compas. Tu peux utiliser du papier calque.</p>')
    comps = [("Je connais le vocabulaire de la symétrie et de la description des figures.", "1", "2"),
             ("Je reconnais un axe de symétrie et je trouve tous les axes d’une figure.", "2 · 3", "6"),
             ("Je reconnais deux figures symétriques par rapport à une droite.", "4", "2"),
             ("Je complète une figure par symétrie sur un quadrillage.", "5", "3"),
             ("Je décris une figure en utilisant le codage et le vocabulaire.", "6 · 7", "4,5"),
             ("Je construis une figure à partir de sa description.", "8", "2,5")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    # 1 vocabulaire
    h.append('<section class="ex"><h2><span class="n">1</span>Le vocabulaire<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Complète avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">aucun · distance · droite · vocabulaire · pliage · plusieurs · dimensions · superposables</div>')
    h.append('<p class="texte">L’axe de symétrie d’une figure est une ' + B("droite", K) + ' qui la partage en deux parties parfaitement ' + B("superposables", K) +
             ' par ' + B("pliage", K) + '. Une figure peut avoir un ou ' + B("plusieurs", K) + ' axes de symétrie, ou n’en avoir ' + B("aucun", K) +
             '. Deux figures symétriques par rapport à un axe sont à la même ' + B("distance", K) + ' de l’axe. Pour décrire une figure, on relève ses propriétés et ses ' +
             B("dimensions", K) + ', et on utilise le ' + B("vocabulaire", K) + ' approprié.</p></section>')

    # 2 axe ou pas
    h.append('<section class="ex"><h2><span class="n">2</span>La droite bleue est-elle un axe de symétrie ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Coche oui ou non. Tu peux utiliser du papier calque.' + pts(K, "0,5 point par figure") + '</p>')
    c = (90, 62)
    figs = [([(-40, 35), (40, 35), (0, -40)], 90),
            ([(-50, -28), (50, -28), (50, 28), (-50, 28)], math.degrees(math.atan2(-56, 100))),
            ([(-33, -33), (33, -33), (33, 33), (-33, 33)], 45),
            ([(-35, -40), (-10, -40), (-10, 15), (35, 15), (35, 40), (-35, 40)], 90),
            ([(40 * math.cos(math.radians(k * 60)), 40 * math.sin(math.radians(k * 60))) for k in range(6)], 0),
            ([(-50, 25), (30, 25), (50, -25), (-30, -25)], 90)]
    cells, sol = [], []
    for i, (poly, ang) in enumerate(figs):
        pg = mv(poly, *c); ok = is_axis(pg, c, math.radians(ang)); sol.append(ok)
        cells.append(f'<div class="fbox"><b>{"ABCDEF"[i]}</b>{SVG(180, 124, P(pg) + L(c, math.radians(ang)))}'
                     f'<div class="q"><span>{box(K, ok)} oui</span><span>{box(K, not ok)} non</span></div></div>')
    h.append('<div class="boxes">' + "".join(cells) + '</div>')
    if K: h.append('<p class="bareme">Axes : ' + ", ".join("ABCDEF"[i] for i, o in enumerate(sol) if o) + '. Attention : la diagonale d’un rectangle (B) n’est pas un axe de symétrie, contrairement à celle du carré (C).</p>')
    h.append('</section>')

    # 3 combien d'axes
    h.append('<section class="ex"><h2><span class="n">3</span>Combien d’axes de symétrie ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Trace en rouge tous les axes de symétrie de chaque figure, puis écris leur nombre.' + pts(K, "0,5 point par figure (axes tracés et nombre juste)") + '</p>')
    shapes = [("le carré", [(-32, -32), (32, -32), (32, 32), (-32, 32)]),
              ("le rectangle", [(-48, -26), (48, -26), (48, 26), (-48, 26)]),
              ("le triangle équilatéral", [(40 * math.cos(math.radians(a)), 40 * math.sin(math.radians(a)) + 6) for a in (-90, 30, 150)]),
              ("le losange", [(0, -42), (28, 0), (0, 42), (-28, 0)]),
              ("le trapèze", [(-45, 25), (45, 25), (22, -25), (-22, -25)]),
              ("le quadrilatère", [(-40, 30), (42, 22), (25, -30), (-30, -20)])]
    cells, counts = [], []
    for i, (nm, poly) in enumerate(shapes):
        pg = mv([(x * 1.3, y * 1.3) for x, y in poly], *c); cen, axs = axes_of(pg); counts.append(len(axs))
        inner = P(pg) + ("".join(L(cen, math.radians(a), RED, 1.4) for a in axs) if K else "")
        cells.append(f'<div class="fbox"><b>{"GHIJKL"[i]}</b> <span style="font-size:10pt">{nm}</span>{SVG(180, 124, inner)}'
                     f'<div class="q"><span>Nombre d’axes : {B(str(len(axs)), K, "s")}</span></div></div>')
    h.append('<div class="boxes">' + "".join(cells) + '</div></section>')

    # 4 figures symétriques
    h.append('<section class="ex"><h2><span class="n">4</span>Les deux figures sont-elles symétriques par rapport à la droite bleue ?<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Coche oui ou non.' + pts(K, "0,5 point par situation") + '</p>')
    S = [(28, 25), (68, 40), (48, 98), (36, 70)]
    sit = [((90, 62), 90, [refl(x, (90, 62), math.radians(90)) for x in S]),
           ((90, 62), 90, mv(S, 74, 0)),
           ((90, 62), 45, [refl(x, (90, 62), math.radians(45)) for x in mv(S, -10, 10)]),
           ((90, 62), 0, mv([refl(x, (90, 62), 0) for x in mv(S, 40, -22)], 0, 14))]
    firsts = [S, S, mv(S, -10, 10), mv(S, 40, -22)]
    cells, sol4 = [], []
    for i, ((p, a, Tg), Sg) in enumerate(zip(sit, firsts)):
        ok = same_set([refl(x, p, math.radians(a)) for x in Sg], Tg); sol4.append(ok)
        cells.append(f'<div class="fbox"><b>{"MNOP"[i]}</b>{SVG(180, 124, P(Sg) + P(Tg) + L(p, math.radians(a)))}'
                     f'<div class="q"><span>{box(K, ok)} oui</span><span>{box(K, not ok)} non</span></div></div>')
    h.append('<div class="boxes" style="grid-template-columns:repeat(4,1fr)">' + "".join(cells) + '</div>')
    if K: h.append('<p class="bareme">Symétriques : ' + ", ".join("MNOP"[i] for i, o in enumerate(sol4) if o) + '. Dans N, la figure est seulement déplacée (pas retournée). Dans P, elle est retournée mais pas à la même distance de l’axe.</p>')
    h.append('</section>')

    # 5 compléter par symétrie
    h.append('<section class="ex"><h2><span class="n">5</span>Complète par symétrie<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Trace le symétrique de chaque figure par rapport à l’axe bleu.' + pts(K, "1,5 point par figure ; 0,75 point si une seule erreur de case") + '</p>')
    sq = 5
    W1, H1, g1 = grid_mm(14, 10)
    f1 = [(7, 1), (4, 1), (2, 3), (2, 5), (4, 5), (4, 8), (7, 8)]
    s1 = g1 + pl(f1, sq) + f'<line x1="{7*sq}" y1="-2" x2="{7*sq}" y2="{H1+2}" stroke="{BLUE}" stroke-width="0.7"/>' + (pl([(14 - x, y) for x, y in f1], sq, RED) if K else "")
    W2, H2, g2 = grid_mm(13, 10)
    f2 = [(1, 5), (1, 2), (4, 2), (4, 4), (7, 1), (10, 4), (12, 5)]
    s2 = g2 + pl(f2, sq) + f'<line x1="-2" y1="{5*sq}" x2="{W2+2}" y2="{5*sq}" stroke="{BLUE}" stroke-width="0.7"/>' + (pl([(x, 10 - y) for x, y in f2], sq, RED) if K else "")
    h.append(f'<div class="two"><div><b>a)</b><svg class="mm" width="{W1}mm" height="{H1}mm" viewBox="-1 -1 {W1+2} {H1+2}">{s1}</svg></div>'
             f'<div><b>b)</b><svg class="mm" width="{W2}mm" height="{H2}mm" viewBox="-1 -1 {W2+2} {H2+2}">{s2}</svg></div></div></section>')

    # 6 décrire une figure
    h.append('<section class="ex"><h2><span class="n">6</span>Observe cette figure<span class="pts">… / 3</span></h2>')
    A, Bp, C, D = (30, 20), (150, 20), (150, 100), (30, 100); E = (150 + 80 * math.sqrt(3) / 2, 60)
    fig = (P([A, Bp, C, D], "#fff") + P([Bp, E, C], "#fff") + rangle(A, Bp, D) + rangle(Bp, A, C) + rangle(C, Bp, D) + rangle(D, A, C)
           + tick(A, Bp, 2) + tick(D, C, 2) + tick(A, D) + tick(Bp, C) + tick(Bp, E) + tick(C, E)
           + T(A[0] - 10, A[1] - 4, "A") + T(Bp[0], Bp[1] - 8, "B") + T(C[0], C[1] + 17, "C") + T(D[0] - 10, D[1] + 12, "D") + T(E[0] + 12, E[1] + 5, "E"))
    h.append(f'<div class="two" style="grid-template-columns:1fr 1.25fr"><div class="fig">{SVG(260, 120, fig)}</div><div><ol class="alpha">'
             f'<li><span>a)</span><span>Quelle est la nature du quadrilatère ABCD ? Justifie avec le codage.{pts(K, "1 point")}</span></li></ol>'
             + ans(K, "ABCD est un rectangle : il a 4 angles droits et ses côtés opposés ont la même longueur (ce n’est pas un carré, car AB et BC n’ont pas le même codage).", 1) +
             f'<ol class="alpha"><li><span>b)</span><span>Quelle est la nature du triangle BCE ? Justifie.{pts(K, "1 point")}</span></li></ol>'
             + ans(K, "BCE est un triangle équilatéral : ses trois côtés [BC], [CE] et [EB] ont la même longueur (même codage).", 1) +
             f'<ol class="alpha"><li><span>c)</span><span>Cite deux droites perpendiculaires : {B("(AB) et (BC)", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>d)</span><span>Cite deux droites parallèles : {B("(AB) et (DC)", K)}{pts(K, "0,5 point")}</span></li></ol></div></div>')
    if K: h.append('<p class="bareme">c) Accepter aussi (AB) et (AD), (BC) et (CD), (CD) et (DA). d) Accepter aussi (AD) et (BC).</p>')
    h.append('</section>')

    # 7 associer
    h.append('<section class="ex"><h2><span class="n">7</span>Associe chaque figure à sa description<span class="pts">… / 1,5</span></h2>')
    sqY = [(40, 25), (100, 25), (100, 85), (40, 85)]
    figY = P(sqY, "#fff") + P([(100, 25), (140, 55), (100, 85)], "#e9e9e9") + tick((100, 25), (140, 55)) + tick((140, 55), (100, 85))
    sqZ = [(60, 25), (120, 25), (120, 85), (60, 85)]
    figZ = P(sqZ, "#fff") + f'<circle cx="90" cy="55" r="{30*math.sqrt(2):.2f}" fill="none" stroke="#111" stroke-width="1.8"/>'
    rX = [(35, 30), (145, 30), (145, 80), (35, 80)]
    figX = P(rX, "#fff") + '<line x1="35" y1="30" x2="145" y2="80" stroke="#111" stroke-width="1.6"/><line x1="145" y1="30" x2="35" y2="80" stroke="#111" stroke-width="1.6"/>'
    h.append('<div class="boxes">' + "".join(f'<div class="fbox"><b>{l}</b>{SVG(180, 110, f)}</div>' for l, f in (("A", figY), ("B", figZ), ("C", figX))) + '</div>')
    desc = [("Un carré et un cercle qui passe par ses quatre sommets.", "B"), ("Un rectangle et ses deux diagonales.", "C"),
            ("Un carré et un triangle isocèle placé à l’extérieur du carré ; ils ont un côté commun.", "A")]
    h.append('<ol class="alpha" style="margin-top:6px">' + "".join(f'<li><span>{i+1}.</span><span>{d} → figure {B(r, K, "s")}{pts(K, "0,5 point") if i == 0 else ""}</span></li>' for i, (d, r) in enumerate(desc)) + '</ol></section>')

    # 8 construire
    h.append('<section class="ex"><h2><span class="n">8</span>Construis la figure décrite<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Fais d’abord un brouillon à main levée, puis construis la figure avec tes instruments dans le cadre.' + pts(K, "carré 1 point, diagonales 0,5 point, cercle 0,5 point, question 0,5 point") + '</p>')
    h.append('<p style="margin:2px 0">« Trace un carré ABCD de 4 cm de côté. Trace ses diagonales [AC] et [BD] : elles se coupent au point O. Trace le cercle de centre O qui passe par les quatre sommets du carré. »</p>')
    inner = ""
    if K:
        a = (25, 10); b = (65, 10); cc = (65, 50); dd = (25, 50); o = (45, 30)
        inner = (f'<polygon points="25,10 65,10 65,50 25,50" fill="none" stroke="{RED}" stroke-width="0.5"/>'
                 f'<line x1="25" y1="10" x2="65" y2="50" stroke="{RED}" stroke-width="0.4"/><line x1="65" y1="10" x2="25" y2="50" stroke="{RED}" stroke-width="0.4"/>'
                 f'<circle cx="45" cy="30" r="{20*math.sqrt(2):.3f}" fill="none" stroke="{BLUE}" stroke-width="0.45"/>'
                 + "".join(f'<text x="{x}" y="{y}" font-size="4" font-weight="700" fill="{RED}">{t}</text>' for t, x, y in (("A", 21, 9), ("B", 66, 9), ("C", 66, 55), ("D", 20, 55), ("O", 47, 29))))
    h.append(f'<div style="display:flex;justify-content:center"><svg width="90mm" height="60mm" viewBox="0 0 90 60" style="border:0.4mm solid #888;border-radius:2mm">{inner}</svg></div>')
    h.append(f'<p class="consigne" style="margin-top:6px">Où se trouve le centre du cercle ? {B("au point O, là où les diagonales se coupent", K, "l")}</p>')
    if K: h.append('<p class="bareme">Tolérance : 1 à 2 mm sur les longueurs. C’est la réponse au « Cherchons et manipulons » de la page 134 : la description d’Esteban ne disait pas où était le centre du cercle.</p>')
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td>{c_}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c_, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        h.append('<p class="foot">Relis bien tes réponses avant de rendre ta copie. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h), sol, counts, sol4

s1, sol, counts, sol4 = doc(False); s2, *_ = doc(True)
print("ex2 axes:", sol, "ex3 nb axes:", counts, "ex4:", sol4)
open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(s1)
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(s2)
