# Évaluation de vocabulaire : V2 · Les familles de mots.
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os, re
OUT = sys.argv[1]
CSS = re.search(r'CSS = """(.*?)"""', open(sys.argv[2]).read(), re.S).group(1)
CSS += """
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px 22px; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px 14px; }
.it { display: flex; gap: 6px; align-items: baseline; }
.it .blank { flex: 1; min-width: 0; }
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 5px 8px; text-align: center; }
table.grid th { background: #eee; font-size: 10pt; }
table.grid td.ans { color: #c0392b; font-weight: 700; }
.intrus { display: flex; gap: 10px; flex-wrap: wrap; }
.intrus span.w { border: 1.3px solid #111; border-radius: 6px; padding: 1px 10px; }
.intrus span.w.x { border-color: #c0392b; color: #c0392b; font-weight: 700; border-width: 2.5px; }
.rel { display: grid; grid-template-columns: 150px 30px 60px 30px 1fr; row-gap: 9px; align-items: center; }
.rel .dot { text-align: center; font-size: 16pt; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def relie(K, left, right, sol):
    if K:
        return '<ol class="alpha">' + "".join(f'<li><span>•</span><span><b>{left[i]}</b> → <span class="ans">{right[sol[i]]}</span></span></li>' for i in range(len(left))) + '</ol>'
    n = max(len(left), len(right))
    return ('<div class="rel">' + "".join(
        f'<span><b>{left[i] if i < len(left) else ""}</b></span><span class="dot">{"•" if i < len(left) else ""}</span><span></span>'
        f'<span class="dot">{"•" if i < len(right) else ""}</span><span>{right[i] if i < len(right) else ""}</span>' for i in range(n)) + '</div>')

def doc(K):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}Évaluation de vocabulaire · Les familles de mots</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10.5pt;line-height:1.35} .ex{margin-top:8px}</style>' if K else '') + '</head><body>']
    h.append('<div class="head"><div><div class="theme">Français · Vocabulaire · V2 · Les familles de mots</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de vocabulaire"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    comps = [("Je connais le vocabulaire : famille de mots, radical, mot simple, préfixe, suffixe, mot dérivé.", "1", "2"),
             ("Je reconnais les mots d’une même famille et je trouve leur radical.", "2 · 3 · 4 · 9", "7,5"),
             ("Je décompose un mot dérivé (préfixe, radical, suffixe).", "5", "3"),
             ("Je connais le sens des préfixes et je forme des mots contraires.", "6 · 7", "5"),
             ("Je forme des mots avec un suffixe.", "8", "2,5")]
    if not K:
        h.append('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
                 + "".join(f'<tr><td style="text-align:left">{c}</td><td>{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')

    # 1
    h.append('<section class="ex"><h2><span class="n">1</span>La leçon<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Complète avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">après · radical · dérivés · devant · famille · simple · jamais · suffixe</div>')
    h.append('<p class="texte">On appelle ' + B("famille", K) + ' de mots l’ensemble des mots formés à partir d’un même radical. Le ' + B("radical", K) + ' est la partie du mot qui ne change ' + B("jamais", K) +
             '. Le mot ' + B("simple", K) + ' est le plus petit mot de la famille. En ajoutant un préfixe ou un ' + B("suffixe", K) + ', on forme des mots ' + B("dérivés", K) +
             '. Le préfixe est placé ' + B("devant", K) + ' le radical ; le suffixe est placé ' + B("après", K) + ' le radical.</p></section>')

    # 2 intrus
    h.append('<section class="ex"><h2><span class="n">2</span>Chasse à l’intrus<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Dans chaque liste, entoure le mot qui n’appartient pas à la famille.' + pts(K, "0,5 point par liste") + '</p>')
    lists = [(["jardin", "jardinier", "jarret", "jardinage"], 2), (["fleur", "fleuriste", "flèche", "fleurir"], 2),
             (["lait", "laid", "laitier", "allaiter"], 1), (["terre", "terrain", "enterrer", "terrible"], 3)]
    h.append("".join(f'<div class="intrus" style="margin:6px 0"><b>{"abcd"[i]})</b>' + "".join(f'<span class="w{" x" if (K and j == k) else ""}">{w}</span>' for j, w in enumerate(l)) + '</div>' for i, (l, k) in enumerate(lists)))
    if K: h.append('<p class="bareme">« laid » se prononce comme « lait » mais n’a pas le même sens : il n’est pas de la même famille. « terrible » vient de « terreur », pas de « terre ».</p>')
    h.append('</section>')

    # 3 radical
    h.append('<section class="ex"><h2><span class="n">3</span>Le radical<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Écris le radical commun à chaque famille de mots.' + pts(K, "0,5 point par radical") + '</p>')
    fam = [("dentiste · dentier · dentaire", "dent"), ("chanter · chanteur · chantonner", "chant"), ("porter · porteur · portable", "port"), ("coiffeur · coiffure · coiffer", "coiff")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{f} →{B(r, K)}</div>' for f, r in fam) + '</div></section>')

    # 4 mot simple
    h.append('<section class="ex"><h2><span class="n">4</span>Le mot simple<span class="pts">… / 1,5</span></h2>')
    h.append('<p class="consigne">Écris le mot simple de la famille.' + pts(K, "0,25 point par mot") + '</p>')
    ms = [("lionceau", "lion"), ("dentiste", "dent"), ("maisonnette", "maison"), ("souriceau", "souris"), ("fleuriste", "fleur"), ("désordre", "ordre")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{a} →{B(b, K)}</div>' for a, b in ms) + '</div></section>')

    # 5 décomposer
    h.append('<section class="ex"><h2><span class="n">5</span>Décompose les mots<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">Complète le tableau. Mets une croix ✗ s’il n’y a pas de préfixe ou pas de suffixe.' + pts(K, "0,5 point par ligne juste") + '</p>')
    dec = [("trident", "tri-", "dent", "✗"), ("lampion", "✗", "lamp", "-ion"), ("préhistoire", "pré-", "histoire", "✗"),
           ("pianiste", "✗", "pian", "-iste"), ("parapluie", "para-", "pluie", "✗"), ("relire", "re-", "lire", "✗")]
    h.append('<table class="grid"><tr><th>Mot dérivé</th><th>Préfixe</th><th>Radical</th><th>Suffixe</th></tr>' +
             "".join(f'<tr><td><b>{m}</b></td>' + "".join(f'<td class="ans">{x}</td>' if K else '<td style="height:26px"></td>' for x in (p, r, s)) + '</tr>' for m, p, r, s in dec) + '</table>')
    if K: h.append('<p class="bareme">Pour « pianiste », accepter le radical « piano » ou « pian ». Pour « relire », accepter le radical « lir » ou « lire ».</p>')
    h.append('</section>')

    # 6 sens préfixes
    h.append('<section class="ex"><h2><span class="n">6</span>Le sens des préfixes<span class="pts">… / 3</span></h2>')
    h.append('<p class="consigne">a) Relie chaque préfixe à son sens.' + pts(K, "0,5 point par liaison juste") + '</p>')
    h.append(relie(K, ["dés- / in- / il- / mal-", "pré-", "para-", "anti-", "re-"], ["protéger", "répétition", "le contraire", "contre", "avant"], {0: 2, 1: 4, 2: 0, 3: 3, 4: 1}))
    h.append(f'<p class="consigne" style="margin-top:8px">b) Dans « trident », le préfixe tri- veut dire {B("trois", K, "s")} : un trident a trois dents.{pts(K, "0,5 point")}</p>')
    h.append('</section>')

    # 7 contraires
    h.append('<section class="ex"><h2><span class="n">7</span>Les contraires<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Écris le contraire de chaque mot en ajoutant un préfixe : <b>dé-</b>, <b>dés-</b>, <b>in-</b>, <b>il-</b> ou <b>mal-</b>.' + pts(K, "0,25 point par mot") + '</p>')
    ct = [("faire", "défaire"), ("lisible", "illisible"), ("heureux", "malheureux"), ("ordre", "désordre"),
          ("visible", "invisible"), ("habile", "malhabile"), ("coller", "décoller"), ("connu", "inconnu")]
    h.append('<div class="grid4">' + "".join(f'<div class="it">{a} →{B(b, K)}</div>' for a, b in ct) + '</div>')
    if K: h.append('<p class="bareme">On ajoute seulement un préfixe au mot donné. Rappel : « dés- » devant une voyelle (désordre), « il- » devant un l (illisible).</p>')
    h.append('</section>')

    # 8 suffixes
    h.append('<section class="ex"><h2><span class="n">8</span>Les suffixes<span class="pts">… / 2,5</span></h2>')
    h.append('<p class="consigne">Forme un mot dérivé avec le suffixe indiqué.' + pts(K, "0,5 point par mot") + '</p>')
    sf = [("art + -iste (métier)", "artiste"), ("fleur + -iste (métier)", "fleuriste"), ("fille + -ette (qui est petite)", "fillette"),
          ("camion + -ette (qui est petit)", "camionnette"), ("souris + -eau (petit)", "souriceau")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{a} =<span class="blank filled ans">{b}</span></div>' if K else f'<div class="it">{a} =<span class="blank"></span></div>' for a, b in sf) + '</div>')
    if K: h.append('<p class="bareme">« camionnette » prend deux n, comme « maisonnette » : accepter « camionette » avec 0,25 point.</p>')
    h.append('</section>')

    # 9 famille de terre
    h.append('<section class="ex"><h2><span class="n">9</span>Trouve des mots de la même famille<span class="pts">… / 2</span></h2>')
    h.append('<p class="consigne">Écris quatre mots de la famille de <b>jardin</b>, puis quatre mots de la famille de <b>dent</b>.' + pts(K, "0,25 point par mot juste") + '</p>')
    if K:
        h.append('<div class="answer-box">jardin : jardinier, jardinière, jardiner, jardinage, jardinet… · dent : dentiste, dentier, dentaire, dentition, édenté, trident…</div>')
    else:
        h.append('<div style="display:grid;grid-template-columns:70px repeat(4,1fr);gap:12px 12px;margin-top:6px">'
                 + '<b>jardin :</b>' + '<span class="blank" style="min-width:0"></span>' * 4 + '<b>dent :</b>' + '<span class="blank" style="min-width:0"></span>' * 4 + '</div>')
    h.append('</section>')

    if K:
        h.append('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
                 '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
                 "".join(f'<tr><td style="text-align:left">{c}</td><td>{e}</td><td>{p}</td></tr>' for c, e, p in comps) +
                 '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
    else:
        h.append('<p class="foot">Relis bien tes réponses avant de rendre ta copie. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
