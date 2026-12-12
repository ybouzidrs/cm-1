# Évaluation de grammaire : G3 les formes de phrases, G5 le groupe nominal, G6 les types de phrases.
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os, re
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 5px 8px; }
table.grid th { background: #eee; font-size: 10pt; }
table.grid td.c, table.grid th.c { width: 92px; text-align: center; }
table.grid td.ans { color: #c0392b; font-weight: 700; }
.pb { margin-top: 6px; }
.pb p { margin: 0 0 2px; }
.bx { border: 2px solid #c0392b; border-radius: 4px; padding: 0 3px; color: #c0392b; font-weight: 700; }
.field { display: flex; gap: 6px; align-items: baseline; margin: 5px 0; }
.field .blank { flex: 1; min-width: 0; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=1): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'
def tick3(K, rows, heads):
    return ('<table class="grid"><tr><th style="text-align:left">Phrase</th>' + "".join(f'<th class="c">{x}</th>' for x in heads) + '</tr>' +
            "".join(f'<tr><td>{p}</td>' + "".join(f'<td class="c">{box(K, j == k)}</td>' for j in range(len(heads))) + '</tr>' for p, k in rows) + '</table>')

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation de grammaire · Phrases et groupe nominal</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10.5pt;line-height:1.33} .ex{margin-top:7px}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Français · Grammaire · G3 les formes de phrases · G5 le groupe nominal · G6 les types de phrases</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de grammaire"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    comps = [("G6 · Je reconnais les types de phrases (déclarative, interrogative, injonctive).", "1", "3"),
             ("G6 · Je sais poser une question de plusieurs façons et donner un ordre.", "2 · 3", "5"),
             ("G3 · Je reconnais les formes de phrases (affirmative, négative, exclamative).", "4", "2"),
             ("G3 · Je transforme une phrase à la forme négative avec les adverbes de négation.", "5 · 6", "4,5"),
             ("G5 · Je reconnais le groupe nominal, son nom noyau et ses enrichissements.", "7 · 8", "5,5")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    # 1 types
    h.append('<section class="ex"><h2><span class="n">1</span>Les types de phrases<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Coche le type de chaque phrase.' + pts(K, "0,5 point par phrase") + '</p>')
    h.append(tick3(K, [("Le chat dort sur le canapé.", 0), ("Où as-tu rangé ton cartable ?", 1), ("Range ta chambre avant le dîner.", 2),
                       ("Est-ce que tu viens au parc ?", 1), ("Ne pas marcher sur la pelouse.", 2), ("Nous partirons en vacances en juillet.", 0)],
                   ["déclarative", "interrogative", "injonctive"]))
    h.append('</section>')

    # 2 questions
    h.append('<section class="ex"><h2><span class="n">2</span>Poser une question<span class="pts">… / 3</span></h2>')
    h.append('<p>Phrase de départ : <b>Tu vas à la piscine.</b></p>')
    h.append('<p class="consigne">Transforme cette phrase en question de trois façons différentes.' + pts(K, "1 point par question : la tournure demandée et le point d’interrogation") + '</p>')
    for lab, a in [("a) avec « est-ce que » :", "Est-ce que tu vas à la piscine ?"), ("b) avec l’inversion verbe / sujet :", "Vas-tu à la piscine ?"),
                   ("c) avec un mot interrogatif (quand, où, pourquoi…) :", "Quand vas-tu à la piscine ? (ou : Pourquoi vas-tu à la piscine ?)")]:
        h.append(f'<p style="margin:6px 0 0">{lab}</p>' + ans(K, a))
    if K: h.append('<p class="bareme">La phrase déclarative avec seulement un point d’interrogation (« Tu vas à la piscine ? ») n’est pas acceptée : la leçon précise qu’elle ne s’utilise qu’à l’oral.</p>')
    h.append('</section>')

    # 3 injonctives
    h.append('<section class="ex"><h2><span class="n">3</span>Donner un ordre<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">a) Transforme ces phrases déclaratives en phrases injonctives, avec un verbe à l’impératif.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("Tu fermes la porte.", "Ferme la porte."), ("Vous rangez vos affaires.", "Rangez vos affaires.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    h.append('<p class="consigne" style="margin-top:6px">b) Écris une interdiction avec un verbe à l’infinitif, pour un panneau à la bibliothèque.' + pts(K, "0,5 point") + '</p>' + ans(K, "Ne pas manger dans la bibliothèque. (ou : Ne pas courir. / Ne pas crier.)"))
    h.append(f'<p class="consigne" style="margin-top:6px">c) Par quel signe se termine une phrase injonctive ? {B("un point ou un point d’exclamation", K, "l")}{pts(K, "0,5 point")}</p>')
    h.append('</section>')

    # 4 formes
    h.append('<section class="ex"><h2><span class="n">4</span>Les formes de phrases<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Coche la forme de chaque phrase.' + pts(K, "0,5 point par phrase") + '</p>')
    h.append(tick3(K, [("Je n’irai pas au rugby demain.", 1), ("Quelle belle surprise !", 2), ("Mon frère joue au football.", 0), ("Elle ne mange jamais de bonbons.", 1)],
                   ["affirmative", "négative", "exclamative"]))
    h.append('</section>')

    # 5 négative
    h.append('<section class="ex"><h2><span class="n">5</span>À la forme négative<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Écris chaque phrase à la forme négative. Attention aux mots en gras : remplace-les par leur opposé (<i>personne, rien, jamais, plus, pas encore</i>).' + pts(K, "0,5 point par phrase") + '</p>')
    neg = [("Je vais au cinéma ce soir.", "Je ne vais pas au cinéma ce soir."), ("Il voit <b>quelqu’un</b> dans la rue.", "Il ne voit personne dans la rue."),
           ("Elle mange <b>quelque chose</b>.", "Elle ne mange rien."), ("Nous allons <b>toujours</b> à la piscine.", "Nous n’allons jamais à la piscine."),
           ("Il pleut <b>encore</b>.", "Il ne pleut plus."), ("Tu as <b>déjà</b> fini.", "Tu n’as pas encore fini.")]
    for q, a in neg:
        h.append(f'<div class="field" style="margin:7px 0">{q} →{B(a, K)}</div>')
    if K: h.append('<p class="bareme">Les deux adverbes de négation doivent être présents (ne / n’ … pas, personne, rien, jamais, plus). Retirer 0,25 point si « ne » devient « n’ » devant une voyelle est oublié.</p>')
    h.append('</section>')

    # 6 adverbes
    h.append('<section class="ex"><h2><span class="n">6</span>Les adverbes de négation<span class="pts">… / 1,5</span></h2>')
    h.append('<p class="consigne">Encadre les adverbes de négation dans chaque phrase.' + pts(K, "0,5 point par phrase") + '</p>')
    def bx(w): return f'<span class="bx">{w}</span>' if K else w
    h.append('<ol class="alpha">'
             f'<li><span>a)</span><span>Je {bx("n’")}ai vu {bx("personne")} dans la cour.</span></li>'
             f'<li><span>b)</span><span>Il {bx("ne")} mange {bx("ni")} pommes {bx("ni")} poires.</span></li>'
             f'<li><span>c)</span><span>Nous {bx("ne")} sortirons {bx("plus")} après le dîner.</span></li></ol>')
    if K: h.append('<p class="bareme">b) « ni … ni » : accepter si l’élève encadre « ne » et les deux « ni ».</p>')
    h.append('</section>')

    # 7 GN tableau
    h.append('<section class="ex"><h2><span class="n">7</span>Le groupe nominal<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Pour chaque groupe nominal, écris le nom noyau, puis coche ce qui l’enrichit.' + pts(K, "0,25 point pour le nom noyau, 0,25 point pour l’enrichissement") + '</p>')
    gn = [("une vieille maison", "maison", 0), ("le vélo de mon frère", "vélo", 1), ("la fille qui chante", "fille", 2),
          ("un gâteau au chocolat", "gâteau", 1), ("un grand arbre fleuri", "arbre", 0), ("le livre que je lis", "livre", 2)]
    h.append('<table class="grid"><tr><th style="text-align:left">Groupe nominal</th><th class="c">Nom noyau</th><th class="c">adjectif(s)</th><th class="c">complément du nom</th><th class="c">proposition</th></tr>' +
             "".join(f'<tr><td>{g}</td><td class="c {"ans" if K else ""}">{n if K else ""}</td>' + "".join(f'<td class="c">{box(K, j == k)}</td>' for j in range(3)) + '</tr>' for g, n, k in gn) + '</table>')
    h.append('</section>')

    # 8 enrichir / réduire
    h.append('<section class="ex"><h2><span class="n">8</span>Enrichir et réduire un groupe nominal<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">a) Enrichis le groupe nominal <b>le chien</b> de trois façons.' + pts(K, "0,5 point par réponse juste") + '</p>')
    for lab, a in [("avec un adjectif :", "le petit chien / le chien noir"), ("avec un complément du nom :", "le chien de ma voisine / le chien à poils longs"),
                   ("avec une proposition :", "le chien qui aboie / le chien que j’ai adopté")]:
        h.append(f'<div class="field">{lab}{B(a, K)}</div>')
    h.append(f'<p class="consigne" style="margin-top:6px">b) Garde seulement les deux mots indispensables du GN : <i>un délicieux biscuit au chocolat</i> → {B("un biscuit", K)}{pts(K, "0,5 point")}</p>')
    h.append(f'<p class="consigne">c) Comment s’appellent ces deux mots ? un {B("déterminant", K)} et le {B("nom noyau", K)}.{pts(K, "0,25 point par mot")}</p>')
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        pass
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
