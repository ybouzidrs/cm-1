# Évaluation d'anglais : Thanksgiving (texte, histoire, vocabulaire de la nourriture).
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
# Les photos (images/00.png à 09.png) sont découpées dans la fiche « Thanksgiving food vocabulary » du cahier.
import sys, os, re, base64
OUT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.food { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px 10px; }
.food .cell { border: 1.3px solid #888; border-radius: 6px; padding: 4px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.food img { height: 22mm; max-width: 100%; object-fit: contain; }
.food .blank { width: 100%; min-width: 0; text-align: center; }
.qcm { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 20px; }
.qcm .q { font-weight: 700; margin-bottom: 2px; }
.qcm .opts { display: flex; flex-direction: column; gap: 2px; }
.rel { display: grid; grid-template-columns: 170px 30px 60px 30px 1fr; row-gap: 8px; align-items: center; }
.rel .dot { text-align: center; font-size: 16pt; }
.field { display: flex; gap: 6px; align-items: baseline; margin: 6px 0; }
.field .blank { flex: 1; min-width: 0; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
WORDS = ["turkey", "mashed potatoes", "gravy", "mac and cheese", "stuffing", "green beans", "bread", "corn", "pumpkin pie", "apple pie"]
IMG = ["data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, "images", f"{i:02d}.png"), "rb").read()).decode() for i in range(10)]
ORDER = [6, 0, 8, 3, 5, 2, 9, 1, 7, 4]

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}English test · Thanksgiving</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10.5pt;line-height:1.33} .ex{margin-top:7px}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Anglais · Culture et vocabulaire · Thanksgiving</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "English test : Thanksgiving"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Name :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    comps = [("Je connais le vocabulaire de la nourriture de Thanksgiving.", "1 · 6", "8"),
             ("Je comprends un texte sur Thanksgiving (date, lieu, repas, traditions).", "2 · 5", "7"),
             ("Je connais l’origine de Thanksgiving et son sens (partage, gratitude).", "3 · 4", "3"),
             ("J’écris un menu en anglais.", "7", "2")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    h.append('<section class="ex"><h2><span class="n">1</span>Thanksgiving food<span class="pts">… / 5</span></h2>')
    h.append('<p class="consigne">Écris le nom de chaque plat en anglais.' + pts(K, "0,5 point par mot ; 0,25 point si une seule lettre est fausse") + '</p>')
    h.append('<div class="food">' + "".join(f'<div class="cell"><img src="{IMG[i]}" alt="">{B(WORDS[i], K)}</div>' for i in ORDER) + '</div></section>')

    h.append('<section class="ex"><h2><span class="n">2</span>Je comprends le texte<span class="pts">… / 4</span></h2>')
    h.append('<p class="consigne">Coche la bonne réponse.' + pts(K, "0,5 point par question") + '</p>')
    qs = [("Dans quel pays fête-t-on Thanksgiving ?", ["au Royaume-Uni", "aux États-Unis", "en France"], 1),
          ("Quand a lieu Thanksgiving ?", ["le premier lundi de novembre", "le quatrième jeudi de novembre", "le 25 décembre"], 1),
          ("En 2026, Thanksgiving est fêté le…", ["jeudi 26 novembre", "jeudi 19 novembre", "lundi 30 novembre"], 0),
          ("Quel est le plat principal ?", ["le poulet", "la dinde rôtie", "le poisson"], 1),
          ("Quels sont les desserts de Thanksgiving ?", ["la tarte à la citrouille et la tarte aux noix de pécan", "la bûche et les crêpes", "la galette et le gâteau au chocolat"], 0),
          ("Comment s’appelait le navire des Britanniques ?", ["le Titanic", "le Mayflower", "le Victory"], 1),
          ("Où a lieu la grande parade de Macy’s ?", ["à Londres", "à Washington", "à New York"], 2),
          ("Que fait-on avec l’os porte-bonheur de la dinde ?", ["un vœu", "une soupe", "un collier"], 0)]
    h.append('<div class="qcm">' + "".join(f'<div><div class="q">{"abcdefgh"[i]}) {q}</div><div class="opts">' + "".join(f'<span>{box(K, j == k)} {o}</span>' for j, o in enumerate(op)) + '</div></div>' for i, (q, op, k) in enumerate(qs)) + '</div></section>')

    h.append('<section class="ex"><h2><span class="n">3</span>L’histoire de Thanksgiving<span class="pts">… / 1,5</span></h2>')
    h.append('<p class="consigne">Complète le texte avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">1621 · Wampanoags · récolte · Pilgrims · 1620 · gratitude</div>')
    h.append('<p class="texte">En ' + B("1620", K, "s") + ', des voyageurs anglais appelés les ' + B("Pilgrims", K) + ' arrivent en Amérique à bord du Mayflower. L’hiver est très dur. Les ' + B("Wampanoags", K) +
             ', un peuple amérindien, les aident à cultiver la terre. En ' + B("1621", K, "s") + ', ils partagent un grand repas pour fêter leur première ' + B("récolte", K) +
             '. Aujourd’hui, Thanksgiving est une journée de partage, d’entraide et de ' + B("gratitude", K) + '.</p>')
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">4</span>Thanksgiving : le partage et la gratitude<span class="pts">… / 1,5</span></h2>')
    h.append('<p class="consigne">Complète le texte avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">entraide · remercier · Wampanoags · Pilgrims · gratitude · Thanksgiving</div>')
    h.append('<p class="texte">En 1620, des voyageurs anglais appelés ' + B("Pilgrims", K) + ' sont arrivés en Amérique. L’hiver a été difficile et ils manquaient de nourriture. Les ' + B("Wampanoags", K) +
             ' (un peuple amérindien) les ont aidés à survivre et à cultiver la terre. En 1621, ils ont partagé un grand repas pour les ' + B("remercier", K) +
             '. Cet événement est l’origine de ' + B("Thanksgiving", K) + ' qui est devenu une fête nationale. Aujourd’hui, Thanksgiving rappelle l’idée de partage, d’' + B("entraide", K) +
             ' et de ' + B("gratitude", K) + '.</p>')
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">5</span>True or false ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Coche vrai (true) ou faux (false).' + pts(K, "0,5 point par ligne") + '</p>')
    vf = [("Thanksgiving réunit les familles autour d’un bon repas.", True, ""), ("L’origine de Thanksgiving remonte à 1921.", False, "1621."),
          ("Les Wampanoags ont aidé les Pilgrims à survivre.", True, ""), ("Pendant Thanksgiving, les Américains regardent du football américain.", True, ""),
          ("« Thanksgiving » veut dire « remerciement » : on dit merci pour les récoltes.", True, ""), ("Le repas de Thanksgiving se mange sans pommes de terre ni légumes.", False, "Il y a des pommes de terre, des haricots verts, du pain de maïs…")]
    h.append('<table class="vf"><tr><th style="text-align:left">Affirmation</th><th class="c">True</th><th class="c">False</th></tr>' +
             "".join(f'<tr><td>{t}{f"<br><span class=bareme>{w}</span>" if (K and w) else ""}</td><td class="c">{box(K, v)}</td><td class="c">{box(K, not v)}</td></tr>' for t, v, w in vf) + '</table></section>')

    h.append('<section class="ex"><h2><span class="n">6</span>English → français<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Relie chaque mot anglais à sa traduction.' + pts(K, "0,5 point par liaison juste") + '</p>')
    left = ["turkey", "mashed potatoes", "gravy", "stuffing", "green beans", "corn"]
    right = ["les haricots verts", "la sauce", "la dinde", "le maïs", "la purée de pommes de terre", "la farce"]
    sol = {0: 2, 1: 4, 2: 1, 3: 5, 4: 0, 5: 3}
    if K:
        h.append('<ol class="alpha">' + "".join(f'<li><span>•</span><span><b>{left[i]}</b> → <span class="ans">{right[sol[i]]}</span></span></li>' for i in range(6)) + '</ol>')
    else:
        h.append('<div class="rel">' + "".join(f'<span><b>{left[i]}</b></span><span class="dot">•</span><span></span><span class="dot">•</span><span>{right[i]}</span>' for i in range(6)) + '</div>')
    h.append('</section>')

    h.append('<section class="ex"><h2><span class="n">7</span>My Thanksgiving menu<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Écris ton menu de Thanksgiving en anglais. Utilise les mots de l’exercice 1.' + pts(K, "0,5 point par ligne juste ; 0,5 point pour l’orthographe") + '</p>')
    rows = [("Main dish (plat principal) :", "turkey and gravy"), ("Side dish (accompagnement) :", "mashed potatoes / green beans"), ("Dessert :", "pumpkin pie / apple pie")]
    h.append("".join(f'<div class="field">{a}{B(b, K)}</div>' for a, b in rows))
    if K: h.append('<p class="bareme">Réponses personnelles : accepter tout plat de la liste, à la bonne place (le plat principal est la dinde ; un dessert doit être une tarte).</p>')
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        h.append('<p class="foot">Check your answers! Happy Thanksgiving!</p>')
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
