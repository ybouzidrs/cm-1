# Évaluation de sciences : les séismes.
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os, re, math
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.rel { display: grid; grid-template-columns: 150px 30px 60px 30px 1fr; row-gap: 9px; align-items: center; }
.rel .dot { text-align: center; font-size: 16pt; }
.row2 { display: grid; grid-template-columns: 1.15fr 1fr; gap: 12px; align-items: center; }
.boxes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.fbox { border: 1.3px solid #888; border-radius: 6px; padding: 4px 6px 6px; }
.fbox svg, .fig svg { display: block; width: 100%; height: auto; }
.field { display: flex; gap: 6px; align-items: baseline; margin: 5px 0; }
.field .blank { flex: 1; min-width: 0; }
"""
RED = "#c0392b"
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=2): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'
def relie(K, left, right, sol, lw=150):
    if K:
        return '<ol class="alpha">' + "".join(f'<li><span>•</span><span><b>{left[i]}</b> → <span class="ans">{right[sol[i]]}</span></span></li>' for i in range(len(left))) + '</ol>'
    n = max(len(left), len(right))
    return (f'<div class="rel" style="grid-template-columns:{lw}px 30px 60px 30px 1fr">' + "".join(
        f'<span><b>{left[i] if i < len(left) else ""}</b></span><span class="dot">{"•" if i < len(left) else ""}</span><span></span>'
        f'<span class="dot">{"•" if i < len(right) else ""}</span><span>{right[i] if i < len(right) else ""}</span>' for i in range(n)) + '</div>')

def schema(K):
    fx, fy = 210, 215; ex, ey = fx, 95
    s = ['<svg viewBox="0 0 420 290" role="img" aria-label="Schéma d’un séisme">',
         '<defs><clipPath id="sol"><rect x="10" y="95" width="400" height="185"/></clipPath></defs>',
         '<rect x="10" y="95" width="400" height="185" fill="#d9d9d9" stroke="#111" stroke-width="1.5"/>',
         '<rect x="10" y="80" width="400" height="15" fill="#bfe3b4" stroke="#111" stroke-width="1.5"/>',
         '<g clip-path="url(#sol)">' + "".join(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="none" stroke="#555" stroke-width="1.3"/>' for r in (25, 50, 80, 115, 155)) + '</g>',
         f'<line x1="120" y1="80" x2="300" y2="280" stroke="#111" stroke-width="3"/>',
         f'<line x1="{fx}" y1="{fy}" x2="{ex}" y2="{ey+4}" stroke="#111" stroke-width="1.5" stroke-dasharray="5 4"/>',
         f'<circle cx="{fx}" cy="{fy}" r="8" fill="{RED}" stroke="#111"/><circle cx="{ex}" cy="{ey-7}" r="7" fill="#f4c430" stroke="#111"/>',
         # tronc d'arbre et maison
         '<rect x="350" y="55" width="8" height="25" fill="#8a5a36"/><circle cx="354" cy="48" r="16" fill="#6fbf5f" stroke="#111"/>',
         '<rect x="40" y="58" width="34" height="22" fill="#fff" stroke="#111"/><polygon points="36,58 57,42 78,58" fill="#c2452d" stroke="#111"/>']
    marks = [(1, (fx, fy), (330, 250)), (2, (ex, ey - 7), (290, 30)), (3, (fx - 80, fy - 20), (40, 165)), (4, (250, 88), (390, 120)), (5, (165, 130), (60, 115))]
    names = {1: "le foyer", 2: "l’épicentre", 3: "les vibrations (ondes sismiques)", 4: "la surface de la Terre", 5: "la cassure (faille)"}
    for n, (px, py), (lx, ly) in marks:
        s.append(f'<line x1="{px}" y1="{py}" x2="{lx}" y2="{ly}" stroke="#111" stroke-width="1.3"/>')
        s.append(f'<circle cx="{lx}" cy="{ly}" r="12" fill="#fff" stroke="#111" stroke-width="1.6"/><text x="{lx}" y="{ly+5}" text-anchor="middle" font-size="14" font-weight="700" fill="#111">{n}</text>')
    s.append('</svg>')
    return "".join(s), names

def plaques(kind):
    s = ['<svg viewBox="0 0 200 120">']
    if kind == "coulisse":
        s.append('<rect x="20" y="15" width="78" height="90" fill="#e3e3e3" stroke="#111" stroke-width="1.6"/><rect x="102" y="15" width="78" height="90" fill="#cfcfcf" stroke="#111" stroke-width="1.6"/>')
        s.append('<polygon points="59,25 47,45 55,45 55,95 63,95 63,45 71,45" fill="#fff" stroke="#111"/><polygon points="141,95 129,75 137,75 137,25 145,25 145,75 153,75" fill="#fff" stroke="#111"/>')
    else:
        s.append('<rect x="15" y="35" width="82" height="50" fill="#e3e3e3" stroke="#111" stroke-width="1.6"/><rect x="103" y="35" width="82" height="50" fill="#cfcfcf" stroke="#111" stroke-width="1.6"/>')
        if kind == "eloigne":
            s.append('<polygon points="25,60 45,48 45,55 85,55 85,65 45,65 45,72" fill="#fff" stroke="#111"/><polygon points="175,60 155,48 155,55 115,55 115,65 155,65 155,72" fill="#fff" stroke="#111"/>')
        else:
            s.append('<polygon points="87,60 67,48 67,55 27,55 27,65 67,65 67,72" fill="#fff" stroke="#111"/><polygon points="113,60 133,48 133,55 173,55 173,65 133,65 133,72" fill="#fff" stroke="#111"/>')
    s.append('</svg>')
    return "".join(s)

def carte(K):
    E = (90, 110)
    vil = [("Pomarède", 140, 85), ("Saint-Brice", 330, 60), ("Lanval", 520, 150)]
    s = ['<svg viewBox="0 0 600 200" role="img" aria-label="Carte de trois villages et de l’épicentre">',
         '<rect x="2" y="2" width="596" height="196" rx="8" fill="#f2f2f2" stroke="#888"/>',
         f'<circle cx="{E[0]}" cy="{E[1]}" r="9" fill="#f4c430" stroke="#111" stroke-width="1.5"/><text x="{E[0]}" y="{E[1]+30}" text-anchor="middle" font-size="14" font-weight="700" fill="#111">épicentre</text>']
    for n, x, y in vil:
        s.append(f'<rect x="{x-9}" y="{y-9}" width="18" height="18" fill="#fff" stroke="#111" stroke-width="1.5"/><text x="{x}" y="{y-14}" text-anchor="middle" font-size="14" font-weight="700" fill="#111">{n}</text>')
    s.append('<line x1="430" y1="185" x2="530" y2="185" stroke="#111" stroke-width="2"/><text x="480" y="178" text-anchor="middle" font-size="12" fill="#111">10 km</text>')
    s.append('</svg>')
    return "".join(s)

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation de sciences · Les séismes</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10pt;line-height:1.28} .ex{margin-top:6px} .fig svg{max-height:52mm} .fbox svg{max-height:22mm} .rel{row-gap:4px}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Sciences · La Terre, une planète active · Les séismes</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de sciences"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    comps = [("Je prélève des informations chiffrées dans un document.", "1", "2,5"),
             ("Je connais le vocabulaire : séisme, plaques tectoniques, foyer, épicentre, ondes sismiques.", "2 · 3", "5"),
             ("J’explique la cause des séismes (les plaques tectoniques).", "4 · 5 · 8", "7,5"),
             ("Je sais ce qui se passe quand la Terre tremble (foyer, épicentre, intensité).", "6 · 7", "5")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    h.append('<section class="ex"><h2><span class="n">1</span>Les séismes en chiffres<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Relie chaque nombre à ce qu’il représente.' + pts(K, "0,5 point par liaison juste") + '</p>')
    h.append(relie(K, ["de 500 000 à 1 000 000", "plus de 2 700", "100 000", "1 000", "15"],
                   ["séismes de forte intensité par an", "séismes ressentis par an", "séismes par an sur la planète", "séismes capables de causer des dégâts par an", "tremblements de terre par jour"],
                   {0: 2, 1: 4, 2: 1, 3: 3, 4: 0}, lw=190))
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">2</span>Qui suis-je ?<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Écris le bon mot. Attention, il y a un mot en trop.' + pts(K, "0,5 point par réponse") + '</p>')
    h.append('<div class="bank">l’épicentre · le magma · un séisme · le foyer · les ondes sismiques · les plaques tectoniques</div><ol class="alpha">')
    for l, d, a in [("a)", "Je suis une secousse, parfois violente, de l’écorce terrestre.", "un séisme"),
                    ("b)", "Nous sommes les grandes parties de la croûte terrestre qui se déplacent.", "les plaques tectoniques"),
                    ("c)", "Je suis l’endroit, sous la surface de la Terre, d’où partent les vibrations.", "le foyer"),
                    ("d)", "Je suis l’endroit à la surface, à la verticale du foyer, où les secousses sont les plus fortes.", "l’épicentre"),
                    ("e)", "Nous sommes les vibrations qui partent du foyer.", "les ondes sismiques")]:
        h.append(f'<li><span>{l}</span><span class="def"><span>{d}</span>{B(a, K)}</span></li>')
    h.append('</ol>')
    if K: h.append('<p class="bareme">Le mot en trop : le magma.</p>')
    h.append('</section>')

    svg, names = schema(K)
    h.append('<section class="ex"><h2><span class="n">3</span>Légende le schéma<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Écris le nom de chaque élément numéroté.' + pts(K, "0,5 point par légende") + '</p>')
    h.append('<div class="bank">la surface de la Terre · le foyer · la cassure (faille) · l’épicentre · les vibrations (ondes sismiques)</div>')
    h.append(f'<div class="row2"><div class="fig">{svg}</div><div>' + "".join(f'<div class="field"><b>{n}.</b>{B(names[n], K)}</div>' for n in range(1, 6)) + '</div></div></section>')

    h.append('<section class="ex"><h2><span class="n">4</span>Les mouvements des plaques<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">a) Pour chaque schéma, coche ce que font les deux plaques.' + pts(K, "0,5 point par schéma") + '</p>')
    kinds = [("collision", 2), ("coulisse", 0), ("eloigne", 1)]
    opts = ["elles coulissent", "elles s’éloignent", "elles entrent en collision"]
    h.append('<div class="boxes">' + "".join(f'<div class="fbox"><b>{"ABC"[i]}</b>{plaques(k)}' + "".join(f'<div>{box(K, j == s_)} {o}</div>' for j, o in enumerate(opts)) + '</div>' for i, (k, s_) in enumerate(kinds)) + '</div>')
    h.append(f'<p class="consigne" style="margin-top:8px">b) Quand les plaques bougent, des cassures ou des frottements se produisent. Que provoquent-ils ? {B("des vibrations qui secouent la surface : un séisme", K, "l")}{pts(K, "0,5 point")}</p>')
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">5</span>La cause des séismes<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Complète le texte avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">vibrations · magma · secousse · puzzle · tectoniques · cassures · écorce · centaine · frottements · plaques</div>')
    h.append('<p class="texte">Un séisme est une ' + B("secousse", K) + ', parfois violente, de l’' + B("écorce", K) + ' terrestre. La croûte terrestre est découpée en très grandes ' + B("plaques", K) +
             ' (les plaques ' + B("tectoniques", K) + ') d’une ' + B("centaine", K) + ' de kilomètres d’épaisseur, qui flottent et se déplacent sur le ' + B("magma", K) +
             '. Elles s’encastrent les unes dans les autres comme les pièces d’un ' + B("puzzle", K) + '. Parfois, des ' + B("cassures", K) + ' ou des ' + B("frottements", K) +
             ' se produisent et provoquent des ' + B("vibrations", K) + ' qui secouent la surface.</p>')
    if K: h.append('<p class="bareme">Accepter « cassures » et « frottements » dans un ordre ou dans l’autre.</p>')
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">6</span>Vrai ou faux ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Coche la bonne case.' + pts(K, "0,5 point par ligne") + '</p>')
    vf = [("Les plaques tectoniques ne bougent jamais.", False, "Elles se déplacent constamment."),
          ("Les plaques tectoniques ont une épaisseur d’une centaine de kilomètres.", True, ""),
          ("Le foyer d’un séisme se trouve sous la surface de la Terre.", True, ""),
          ("Plus on s’éloigne de l’épicentre, plus les secousses sont fortes.", False, "Plus on s’éloigne, moins elles sont fortes."),
          ("Tous les séismes sont ressentis par les habitants.", False, "Seulement 100 000 sur 500 000 à 1 000 000 par an."),
          ("Les secousses les plus fortes sont ressenties à l’épicentre.", True, "")]
    h.append('<table class="vf"><tr><th style="text-align:left">Affirmation</th><th class="c">Vrai</th><th class="c">Faux</th></tr>' +
             "".join(f'<tr><td>{t}{f"<br><span class=bareme>{w}</span>" if (K and w) else ""}</td><td class="c">{box(K, v)}</td><td class="c">{box(K, not v)}</td></tr>' for t, v, w in vf) + '</table></section>')

    h.append('<section class="ex"><h2><span class="n">7</span>Trois villages et un séisme<span class="pts">… / 2</span></h2>')
    h.append('<p>Un séisme vient de se produire. Observe la carte : elle montre l’épicentre et trois villages.</p>')
    h.append(f'<div class="fig" style="max-width:150mm;margin:4px auto">{carte(K)}</div>')
    h.append(f'<ol class="alpha"><li><span>a)</span><span>Dans quel village les secousses sont-elles les plus fortes ? {B("Pomarède", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>b)</span><span>Dans quel village sont-elles les plus faibles ? {B("Lanval", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>c)</span><span>Explique pourquoi.{pts(K, "1 point")}</span></li></ol>')
    h.append(ans(K, "Pomarède est le village le plus proche de l’épicentre, Lanval le plus éloigné. Plus on s’éloigne de l’épicentre, moins les secousses sont fortes.", 2))
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">8</span>Je réponds à la question du début<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">« Quelle est la cause des séismes ? » Réponds en quelques phrases. Utilise les mots : <i>plaques tectoniques</i>, <i>se déplacent</i>, <i>vibrations</i>, <i>foyer</i>.' + pts(K, "3 points : voir les critères ci-dessous") + '</p>')
    h.append(ans(K, "L’écorce terrestre est découpée en plaques tectoniques qui se déplacent constamment sur le magma. À certains endroits, elles coulissent, s’éloignent ou entrent en collision. Des cassures ou des frottements se produisent alors sous la surface, au foyer du séisme. Ils provoquent des vibrations qui secouent la surface : c’est un séisme.<br><span class=\"bareme\">1 point : les plaques tectoniques qui se déplacent · 1 point : les cassures ou les frottements · 1 point : les vibrations qui partent du foyer et secouent la surface.</span>", 5))
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        h.append('<p class="foot">Relis bien tes réponses avant de rendre ta copie. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
