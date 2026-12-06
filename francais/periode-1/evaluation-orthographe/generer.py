# Évaluation d'orthographe : leçons O6 à O10 (pluriel, ou/où, g/gu, g/ge, son/sont).
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os, re
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px 22px; }
.grid5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px 12px; }
.it { display: flex; gap: 6px; align-items: baseline; }
.it .blank { flex: 1; min-width: 0; }
.w { font-size: 12.5pt; }
.grid5 > div { white-space: nowrap; }
table.grid.wide th.c, table.grid.wide td.c { width: 190px; }
.w .blank { min-width: 34px; text-align: center; }
.lines-p { line-height: 2.3; }
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 5px 8px; }
table.grid th { background: #eee; font-size: 10pt; }
table.grid td.c, table.grid th.c { width: 70px; text-align: center; }
.doc { border: 1.5px solid #555; border-radius: 8px; padding: 8px 12px; background: #fafafa; line-height: 2; font-size: 12pt; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def S(a, K): return f'<span class="blank filled ans" style="min-width:24px">{a}</span>' if K else '<span class="blank" style="min-width:30px"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=1): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation d’orthographe · O6 à O10</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10.5pt;line-height:1.35} .ex{margin-top:8px}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Français · Orthographe · O6 à O10 : le pluriel, ou / où, g / gu, g / ge, son / sont</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation d’orthographe"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    comps = [("O6 · Je marque le pluriel des noms, des adjectifs et des verbes.", "1 · 2", "6"),
             ("O7 · J’écris correctement « ou » et « où ».", "3", "3"),
             ("O8 · J’écris correctement « g » et « gu ».", "4", "2,5"),
             ("O9 · J’écris correctement « g » et « ge ».", "5 · 6", "3,5"),
             ("O10 · J’écris correctement « son » et « sont ».", "7", "3"),
             ("Je relis un texte et je corrige les erreurs.", "8", "2")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    # 1 pluriel des groupes
    h.append('<section class="ex"><h2><span class="n">1</span>Mets au pluriel<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Écris chaque groupe de mots au pluriel.' + pts(K, "0,5 point par groupe : le déterminant, le nom et l’adjectif doivent être justes") + '</p>')
    g1 = [("le chat noir", "les chats noirs"), ("une fleur rouge", "des fleurs rouges"), ("le grand arbre", "les grands arbres"),
          ("une petite maison", "des petites maisons"), ("le peintre célèbre", "les peintres célèbres"), ("une couleur éclatante", "des couleurs éclatantes")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{a} → {B(b, K)}</div>' for a, b in g1) + '</div>')
    if K: h.append('<p class="bareme">Accepter « de petites maisons ».</p>')
    h.append('</section>')

    # 2 terminaisons
    h.append('<section class="ex"><h2><span class="n">2</span>Les marques du pluriel<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Complète avec <b>s</b>, <b>nt</b>, ou une croix <b>✗</b> s’il ne faut rien ajouter. Pour le verbe, pense à remplacer le sujet par « ils / elles ».' + pts(K, "0,25 point par case") + '</p>')
    h.append('<p class="lines-p w">'
             f'a) Les artiste{S("s", K)} surréaliste{S("s", K)} se rencontre{S("nt", K)} à Paris.<br>'
             f'b) Les élève{S("s", K)} dessine{S("nt", K)} des cercle{S("s", K)} bleu{S("s", K)}.<br>'
             f'c) Mes petite{S("s", K)} sœur{S("s", K)} regarde{S("nt", K)} un film.<br>'
             f'd) Ce soir, Léa chante{S("✗", K)} une chanson.</p>')
    if K: h.append('<p class="bareme">d) « Léa » se remplace par « elle » (singulier) : le verbe ne prend pas -nt.</p>')
    h.append('</section>')

    # 3 ou / où
    h.append('<section class="ex"><h2><span class="n">3</span>« ou » ou « où » ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">a) Complète avec <b>ou</b> ou <b>où</b>. N’oublie pas la majuscule en début de phrase.' + pts(K, "0,25 point par phrase") + '</p>')
    s3 = [("Veux-tu du jus d’orange ", "ou", " de pomme ?"), ("", "Où", " as-tu rangé tes crayons ?"), ("Je ne sais pas ", "où", " il habite."), ("Tu viens lundi ", "ou", " mardi ?"),
          ("La ville ", "où", " je suis né est petite."), ("Prends le bus ", "ou", " le métro."), ("", "Où", " se cache le chat ?"), ("Il fera beau ", "ou", " il pleuvra.")]
    h.append('<div class="grid2">' + "".join(f'<div>{i+1}. {a}{S(w, K)}{b}</div>' for i, (a, w, b) in enumerate(s3)) + '</div>')
    h.append('<p class="consigne" style="margin-top:8px">b) Dans la phrase 1, comment sais-tu qu’on écrit « ou » sans accent ?' + pts(K, "1 point") + '</p>')
    h.append(ans(K, "On peut le remplacer par « ou bien » : il marque un choix entre deux choses (c’est une conjonction de coordination)."))
    h.append('</section>')

    # 4 g / gu
    h.append('<section class="ex"><h2><span class="n">4</span>« g » ou « gu » ?<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Complète chaque mot avec <b>g</b> ou <b>gu</b> pour entendre le son [g].' + pts(K, "0,25 point par mot") + '</p>')
    g4 = [("une ba", "gu", "e"), ("la ", "g", "are"), ("un ", "gu", "ide"), ("une ", "g", "alette"), ("une ", "gu", "êpe"),
          ("la ", "gu", "itare"), ("un ", "g", "orille"), ("la lan", "gu", "e"), ("un ", "g", "obelet"), ("", "g", "lisser")]
    h.append('<div class="grid5 w">' + "".join(f'<div>{a}{S(x, K)}{b}</div>' for a, x, b in g4) + '</div>')
    if K: h.append('<p class="bareme">Règle : « g » devant a, o, u ou une consonne ; « gu » devant e et i.</p>')
    h.append('</section>')

    # 5 g / ge
    h.append('<section class="ex"><h2><span class="n">5</span>« g » ou « ge » ?<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Complète chaque mot avec <b>g</b> ou <b>ge</b> pour entendre le son [ʒ] (comme dans « danger »).' + pts(K, "0,25 point par mot") + '</p>')
    g5 = [("un pi", "ge", "on"), ("la ", "g", "irafe"), ("nous man", "ge", "ons"), ("le ", "g", "ymnase"), ("une oran", "ge", "ade"),
          ("la pla", "g", "e"), ("il na", "ge", "ait"), ("un ", "g", "enou"), ("un bour", "ge", "on"), ("la ", "g", "elée")]
    h.append('<div class="grid5 w">' + "".join(f'<div>{a}{S(x, K)}{b}</div>' for a, x, b in g5) + '</div>')
    if K: h.append('<p class="bareme">Règle : « g » devant e, i, y ; « ge » devant a, o, u.</p>')
    h.append('</section>')

    # 6 classer
    h.append('<section class="ex"><h2><span class="n">6</span>Quel son fait la lettre g ?<span class="pts">… / 1</span></h2>')
    h.append('<p class="consigne">Coche le son que tu entends.' + pts(K, "0,25 point par mot") + '</p>')
    g6 = [("un gâteau", 0), ("le givre", 1), ("une figure", 0), ("la rougeur", 1)]
    h.append('<table class="grid wide"><tr><th style="text-align:left">Mot</th><th class="c">[g] comme dans « gare »</th><th class="c">[ʒ] comme dans « girafe »</th></tr>'
             + "".join(f'<tr><td>{m}</td><td class="c">{box(K, k == 0)}</td><td class="c">{box(K, k == 1)}</td></tr>' for m, k in g6) + '</table></section>')

    # 7 son / sont
    h.append('<section class="ex"><h2><span class="n">7</span>« son » ou « sont » ?<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">a) Complète avec <b>son</b> ou <b>sont</b>.' + pts(K, "0,25 point par case") + '</p>')
    h.append('<p class="lines-p w">'
             f'1. Les enfants {S("sont", K)} dans la cour.<br>'
             f'2. Léo range {S("son", K)} cartable.<br>'
             f'3. Mes amis {S("sont", K)} très gentils.<br>'
             f'4. Elle a perdu {S("son", K)} parapluie.<br>'
             f'5. {S("Son", K)} chien et {S("son", K)} chat {S("sont", K)} malades.<br>'
             f'6. Les pommes {S("sont", K)} mûres.</p>')
    h.append(f'<p class="consigne">b) Écris la phrase 6 à l’imparfait : Les pommes {B("étaient", K)} mûres.{pts(K, "0,5 point")}</p>')
    h.append(f'<p class="consigne">c) Dans la phrase 2, remplace « son » par un autre déterminant possessif : Léo range {B("mon", K, "s")} cartable… Ça marche, donc c’est un {B("déterminant possessif", K)}.{pts(K, "0,25 point par case")}</p>')
    h.append('</section>')

    # 8 texte
    h.append('<section class="ex"><h2><span class="n">8</span>Je relis et je corrige<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Ce texte contient <b>4 erreurs</b>. Souligne-les, puis écris les mots corrigés.' + pts(K, "0,5 point par erreur trouvée et corrigée") + '</p>')
    h.append('<div class="doc">Mes cousins son à la plage. Ils ramassent des coquillage et regardent les vagues. Le soir, ils jouent de la gitare près du feu. Ou est leur chien ? Il dort sous le parasol.</div>')
    corr = [("son", "sont"), ("coquillage", "coquillages"), ("gitare", "guitare"), ("Ou", "Où")]
    h.append('<div class="grid2" style="grid-template-columns:repeat(4,1fr);margin-top:6px">' + "".join(f'<div class="it">{i+1}. {B(c if K else "", K)}</div>' for i, (e, c) in enumerate(corr)) + '</div>')
    if K: h.append('<p class="bareme">son → sont (on peut dire « étaient ») · coquillage → coquillages (pluriel) · gitare → guitare (gu devant i) · Ou → Où (idée de lieu, pas « ou bien »).</p>')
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
