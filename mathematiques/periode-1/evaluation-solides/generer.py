# Évaluation : reconnaître et décrire des solides (p. 154).
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
# Les patrons du cube sont vérifiés en « faisant rouler » un cube sur les cases : un patron est juste si les 6 faces sont différentes.
import sys, os, re, math
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.boxes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px 12px; }
.fbox { border: 1.3px solid #888; border-radius: 6px; padding: 4px 6px 6px; break-inside: avoid; }
.fbox svg { display: block; width: 100%; height: auto; max-height: 30mm; }
.fbox .q { display: flex; justify-content: center; gap: 14px; font-size: 10.5pt; margin-top: 2px; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 16px; align-items: center; }
.fig svg { display: block; width: 100%; height: auto; }
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 5px 8px; text-align: center; }
table.grid th { background: #eee; font-size: 10pt; }
table.grid td.l { text-align: left; }
table.grid td.c, table.grid th.c { width: 70px; }
.field { display: flex; gap: 6px; align-items: baseline; margin: 5px 0; }
.field .blank { flex: 1; min-width: 0; }
"""
RED = "#c0392b"
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=2): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'

# ---------- dessin en perspective cavalière ----------
CA, CK = math.radians(35), 0.5
def P(x, y, z, o): return (o[0] + x + CK * z * math.cos(CA), o[1] - y - CK * z * math.sin(CA))
def seg(a, b, dash=False, color="#111", w=1.8):
    return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{color}" stroke-width="{w}"' + (' stroke-dasharray="5 4"' if dash else '') + '/>'
def poly(pts_, fill): return '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts_) + f'" fill="{fill}" stroke="none"/>'
def wrap(inner, w=180, h=130): return f'<svg viewBox="0 0 {w} {h}">{inner}</svg>'

def pave(w, h, d, o, fill="#ececec", hidden=True, hid_color="#111"):
    V = {k: P(*k, o) for k in [(x, y, z) for x in (0, w) for y in (0, h) for z in (0, d)]}
    s = poly([V[(0, 0, 0)], V[(w, 0, 0)], V[(w, h, 0)], V[(0, h, 0)]], fill)
    s += poly([V[(0, h, 0)], V[(w, h, 0)], V[(w, h, d)], V[(0, h, d)]], fill) + poly([V[(w, 0, 0)], V[(w, 0, d)], V[(w, h, d)], V[(w, h, 0)]], fill)
    edges = [((0,0,0),(w,0,0)),((w,0,0),(w,h,0)),((w,h,0),(0,h,0)),((0,h,0),(0,0,0)),((0,h,0),(0,h,d)),((w,h,0),(w,h,d)),((w,0,0),(w,0,d)),
             ((0,h,d),(w,h,d)),((w,h,d),(w,0,d))]
    s += "".join(seg(V[a], V[b]) for a, b in edges)
    hid = [((0,0,d),(w,0,d)),((0,0,d),(0,h,d)),((0,0,0),(0,0,d))]
    if hidden: s += "".join(seg(V[a], V[b], True, hid_color, 1.5) for a, b in hid)
    return s, V
def pyramide(s_, h, o, fill="#ececec", base=4):
    if base == 4:
        b = [(0, 0, 0), (s_, 0, 0), (s_, 0, s_), (0, 0, s_)]; apex = (s_ / 2, h, s_ / 2)
    else:
        b = [(0, 0, 0), (s_, 0, 0), (s_ * 0.55, 0, s_ * 1.1)]; apex = (s_ * 0.5, h, s_ * 0.35)
    Bp = [P(*v, o) for v in b]; A = P(*apex, o)
    s = poly([Bp[0], Bp[1], A], fill) + poly([Bp[1], Bp[2], A], fill)
    if base == 4:
        s += seg(Bp[0], Bp[1]) + seg(Bp[1], Bp[2]) + seg(A, Bp[0]) + seg(A, Bp[1]) + seg(A, Bp[2])
        s += seg(Bp[2], Bp[3], True) + seg(Bp[3], Bp[0], True) + seg(A, Bp[3], True)
    else:
        s += seg(Bp[0], Bp[1]) + seg(Bp[1], Bp[2]) + seg(A, Bp[0]) + seg(A, Bp[1]) + seg(A, Bp[2]) + seg(Bp[2], Bp[0], True)
    return s
def cylindre(cx, cy, rx, ry, h, fill="#ececec"):
    return (f'<rect x="{cx-rx}" y="{cy-h}" width="{2*rx}" height="{h}" fill="{fill}"/><ellipse cx="{cx}" cy="{cy-h}" rx="{rx}" ry="{ry}" fill="#f6f6f6" stroke="#111" stroke-width="1.8"/>'
            f'<path d="M{cx-rx},{cy} A{rx},{ry} 0 0 0 {cx+rx},{cy}" fill="{fill}" stroke="#111" stroke-width="1.8"/>'
            f'<path d="M{cx-rx},{cy} A{rx},{ry} 0 0 1 {cx+rx},{cy}" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="5 4"/>'
            + seg((cx - rx, cy - h), (cx - rx, cy)) + seg((cx + rx, cy - h), (cx + rx, cy)))
def cone(cx, cy, rx, ry, h, fill="#ececec"):
    return (f'<path d="M{cx-rx},{cy} L{cx},{cy-h} L{cx+rx},{cy} A{rx},{ry} 0 0 1 {cx-rx},{cy} Z" fill="{fill}" stroke="#111" stroke-width="1.8"/>'
            f'<path d="M{cx-rx},{cy} A{rx},{ry} 0 0 1 {cx+rx},{cy}" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="5 4"/>')
def boule(cx, cy, r, fill="#ececec"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#111" stroke-width="1.8"/>'
            f'<path d="M{cx-r},{cy} A{r},{r*0.3} 0 0 0 {cx+r},{cy}" fill="none" stroke="#111" stroke-width="1.5"/>'
            f'<path d="M{cx-r},{cy} A{r},{r*0.3} 0 0 1 {cx+r},{cy}" fill="none" stroke="#111" stroke-width="1.3" stroke-dasharray="5 4"/>')

SOLIDS = {
    "cube": lambda: pave(62, 62, 62, (50, 108))[0],
    "pavé droit": lambda: pave(96, 46, 50, (30, 100))[0],
    "pyramide": lambda: pyramide(80, 92, (45, 112)),
    "cône": lambda: cone(90, 108, 42, 12, 92),
    "cylindre": lambda: cylindre(90, 110, 36, 11, 84),
    "boule": lambda: boule(90, 66, 50),
}

# ---------- patrons du cube ----------
def roll_valid(cells):
    cells = set(cells); start = min(cells)
    st = {start: dict(D=0, U=1, N=2, S=3, E=4, W=5)}; todo = [start]
    while todo:
        c = todo.pop(); o = st[c]; x, y = c
        for (dx, dy, f) in ((1, 0, "E"), (-1, 0, "W"), (0, -1, "N"), (0, 1, "S")):
            n = (x + dx, y + dy)
            if n in cells and n not in st:
                q = dict(o)
                if f == "E": q.update(D=o["E"], E=o["U"], U=o["W"], W=o["D"])
                if f == "W": q.update(D=o["W"], W=o["U"], U=o["E"], E=o["D"])
                if f == "N": q.update(D=o["N"], N=o["U"], U=o["S"], S=o["D"])
                if f == "S": q.update(D=o["S"], S=o["U"], U=o["N"], N=o["D"])
                st[n] = q; todo.append(n)
    return len(cells) == 6 and len(st) == 6 and len({st[c]["D"] for c in cells}) == 6
NETS = [[(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],
        [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
        [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)],
        [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 1)],
        [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
        [(0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (2, 0)]]
def net_svg(cells, ok, K, sq=24):
    W = (max(x for x, _ in cells) + 1) * sq; H = (max(y for _, y in cells) + 1) * sq
    ox, oy = (180 - W) / 2, (110 - H) / 2
    fill = ("#d9f5d0" if ok else "#fbe2e5") if K else "#f2f2f2"
    return wrap("".join(f'<rect x="{ox+x*sq}" y="{oy+y*sq}" width="{sq}" height="{sq}" fill="{fill}" stroke="#111" stroke-width="1.6"/>' for x, y in cells), 180, 110)

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation de géométrie · Les solides</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10.5pt;line-height:1.32} .ex{margin-top:7px} .fbox svg{max-height:24mm}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Mathématiques · Espace et géométrie · Reconnaître et décrire des solides (p. 154)</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de géométrie"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    comps = [("Je connais le vocabulaire : solide, face, arête, sommet.", "1 · 7", "4"),
             ("Je reconnais et je nomme les solides usuels.", "2 · 4 · 6", "7"),
             ("Je distingue les solides dont toutes les faces sont des polygones.", "3", "2"),
             ("Je décris un solide (nombre de faces, d’arêtes, de sommets, forme des faces).", "5", "4"),
             ("Je reconnais un patron du cube.", "8", "3")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td style="text-align:left">{c}</td><td>{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    # 1 vocabulaire
    h.append('<section class="ex"><h2><span class="n">1</span>Le vocabulaire<span class="pts">… / 2</span></h2>')
    s, V = pave(120, 60, 70, (40, 120), fill="#ececec")
    s = poly([V[(0, 0, 0)], V[(120, 0, 0)], V[(120, 60, 0)], V[(0, 60, 0)]], "#cfe3ff") + s
    s += seg(V[(120, 60, 0)], V[(120, 60, 70)], color=RED, w=3.5) + f'<circle cx="{V[(0,60,70)][0]:.1f}" cy="{V[(0,60,70)][1]:.1f}" r="5" fill="{RED}"/>'
    def call(p, q, n):
        return seg(p, q, w=1.2) + f'<circle cx="{q[0]}" cy="{q[1]}" r="11" fill="#fff" stroke="#111" stroke-width="1.5"/><text x="{q[0]}" y="{q[1]+5}" text-anchor="middle" font-size="13" font-weight="700">{n}</text>'
    mid = ((V[(120,60,0)][0] + V[(120,60,70)][0]) / 2, (V[(120,60,0)][1] + V[(120,60,70)][1]) / 2)
    s += call(V[(0, 60, 70)], (30, 18), 1) + call(mid, (225, 42), 2) + call((80, 95), (30, 140), 3)
    h.append(f'<div class="two"><div class="fig" style="max-width:75mm">{wrap(s, 260, 160)}</div><div>'
             + "".join(f'<div class="field"><b>{n}.</b> {B(a, K)}</div>' for n, a in ((1, "un sommet"), (2, "une arête"), (3, "une face"))) +
             f'<p style="margin-top:8px">Un solide est une forme géométrique en {B("volume", K)}.</p></div></div>')
    if K: h.append('<p class="bareme">0,5 point par réponse.</p>')
    h.append('</section>')

    # 2 nommer
    h.append('<section class="ex"><h2><span class="n">2</span>Nomme les solides<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Écris le nom de chaque solide.' + pts(K, "0,5 point par nom") + '</p>')
    h.append('<div class="bank">cube · pavé droit · pyramide · cône · cylindre · boule</div>')
    order = ["cylindre", "pyramide", "cube", "boule", "pavé droit", "cône"]
    h.append('<div class="boxes">' + "".join(f'<div class="fbox"><b>{"ABCDEF"[i]}</b>{wrap(SOLIDS[n]())}<div class="field">{B(n, K)}</div></div>' for i, n in enumerate(order)) + '</div></section>')

    # 3 polygones
    h.append('<section class="ex"><h2><span class="n">3</span>Des faces qui sont des polygones ?<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Pour chaque solide de l’exercice 2, coche oui si <b>toutes ses faces sont des polygones</b>, non sinon.' + pts(K, "0,25 point par solide") + '</p>')
    poly_ok = {"cube": 1, "pavé droit": 1, "pyramide": 1, "cône": 0, "cylindre": 0, "boule": 0}
    h.append('<table class="grid"><tr><th></th>' + "".join(f'<th>{"ABCDEF"[i]}</th>' for i in range(6)) + '</tr>'
             '<tr><td class="l">oui</td>' + "".join(f'<td>{box(K, poly_ok[n])}</td>' for n in order) + '</tr>'
             '<tr><td class="l">non</td>' + "".join(f'<td>{box(K, not poly_ok[n])}</td>' for n in order) + '</tr></table>')
    h.append(f'<p class="consigne" style="margin-top:6px">Pourquoi le cylindre n’est-il pas dans cette catégorie ?{pts(K, "0,5 point")}</p>')
    h.append(ans(K, "Parce qu’il a une face courbe (arrondie) : elle n’est pas un polygone. Ses deux autres faces sont des disques.", 1))
    h.append('</section>')

    # 4 objets
    h.append('<section class="ex"><h2><span class="n">4</span>Les objets du quotidien<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">À quel solide ressemble chaque objet ?' + pts(K, "0,25 point par objet") + '</p>')
    obj = [("une boîte à chaussures", "un pavé droit"), ("un dé à jouer", "un cube"), ("une canette", "un cylindre"), ("un cornet de glace", "un cône"),
           ("un ballon de football", "une boule"), ("la pyramide du Louvre", "une pyramide"), ("un rouleau d’essuie-tout", "un cylindre"), ("une brique de lait", "un pavé droit")]
    h.append('<div class="two" style="align-items:start">' + "".join(f'<div class="field">{o} →{B(a, K)}</div>' for o, a in obj) + '</div></section>')

    # 5 tableau
    h.append('<section class="ex"><h2><span class="n">5</span>Décris les solides<span class="pts">… / 4</span></h2>')
    h.append('<p class="consigne">Observe bien les dessins (n’oublie pas les arêtes cachées), puis complète le tableau.' + pts(K, "0,25 point par case") + '</p>')
    tet = pyramide(90, 86, (40, 115), base=3)
    h.append('<div class="boxes" style="grid-template-columns:repeat(4,1fr)">' + "".join(f'<div class="fbox"><b>{n}</b>{wrap(f)}</div>' for n, f in (("cube", SOLIDS["cube"]()), ("pavé droit", SOLIDS["pavé droit"]()), ("pyramide à base carrée", SOLIDS["pyramide"]()), ("le tétra’aide", tet))) + '</div>')
    rows = [("le cube", "6", "12", "8", "6 carrés"), ("le pavé droit", "6", "12", "8", "6 rectangles"),
            ("la pyramide à base carrée", "5", "8", "5", "1 carré et 4 triangles"), ("le tétra’aide (pyramide à base triangulaire)", "4", "6", "4", "4 triangles")]
    h.append('<table class="grid" style="margin-top:6px"><tr><th style="text-align:left">Solide</th><th>Faces</th><th>Arêtes</th><th>Sommets</th><th>Forme des faces</th></tr>' +
             "".join(f'<tr><td class="l">{n}</td>' + "".join(f'<td class="{"ans" if K else ""}" style="height:24px;{"color:#c0392b;font-weight:700" if K else ""}">{v if K else ""}</td>' for v in (f, a, so, fo)) + '</tr>' for n, f, a, so, fo in rows) + '</table>')
    if K: h.append('<p class="bareme">Pavé droit : accepter « des rectangles (parfois 2 carrés) ». Le tétra’aide correspond au « Cherchons et manipulons » de la page 154.</p>')
    h.append('</section>')

    # 6 qui suis-je
    h.append('<section class="ex"><h2><span class="n">6</span>Qui suis-je ?<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Écris le nom du solide.' + pts(K, "0,5 point par réponse") + '</p><ol class="alpha">')
    for l, d, a in [("a)", "J’ai 6 faces qui sont toutes des carrés.", "le cube"), ("b)", "Je n’ai ni arête ni sommet, et je roule dans tous les sens.", "la boule"),
                    ("c)", "J’ai deux faces en forme de disque et une face courbe.", "le cylindre"), ("d)", "J’ai une base et des faces triangulaires qui se rejoignent en un même sommet.", "la pyramide")]:
        h.append(f'<li><span>{l}</span><span class="def"><span>{d}</span>{B(a, K)}</span></li>')
    h.append('</ol></section>')

    # 7 arêtes cachées
    h.append('<section class="ex"><h2><span class="n">7</span>Les arêtes cachées<span class="pts">… / 2</span></h2>')
    s, V = pave(120, 60, 70, (40, 120), hidden=K, hid_color=RED)
    h.append(f'<div class="two"><div class="fig" style="max-width:75mm">{wrap(s, 260, 160)}</div><div>'
             f'<p class="consigne">a) Ce pavé droit est dessiné sans ses arêtes cachées. Trace-les en pointillés avec ta règle.{pts(K, "0,5 point par arête")}</p>'
             f'<p class="consigne" style="margin-top:8px">b) Combien d’arêtes as-tu ajoutées ? {B("3", K, "s")}{pts(K, "0,5 point")}</p></div></div>')
    if K: h.append('<p class="bareme">Les 3 arêtes cachées partent du sommet caché, en bas à l’arrière à gauche.</p>')
    h.append('</section>')

    # 8 patrons
    h.append('<section class="ex"><h2><span class="n">8</span>Les patrons du cube<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Un patron est une figure que l’on découpe et que l’on plie pour fabriquer un solide. Ces figures sont-elles des patrons de cube ? Coche oui ou non.' + pts(K, "0,5 point par figure") + '</p>')
    sol = [roll_valid(n) for n in NETS]
    h.append('<div class="boxes">' + "".join(f'<div class="fbox"><b>{"GHIJKL"[i]}</b>{net_svg(n, ok, K)}<div class="q"><span>{box(K, ok)} oui</span><span>{box(K, not ok)} non</span></div></div>' for i, (n, ok) in enumerate(zip(NETS, sol))) + '</div>')
    if K: h.append('<p class="bareme">Patrons du cube : ' + ", ".join("GHIJKL"[i] for i, o in enumerate(sol) if o) + '. Les autres figures ont 6 carrés mais, une fois pliées, deux carrés se superposent et une face reste ouverte. On peut faire vérifier en découpant et en pliant.</p>')
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td style="text-align:left">{c}</td><td>{e}</td><td>{p}</td></tr>' for c, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        h.append('<p class="foot">Relis bien tes réponses avant de rendre ta copie. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h), sol

s1, sol = doc(False); s2, _ = doc(True)
print("patrons valides :", sol)
open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(s1)
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(s2)
