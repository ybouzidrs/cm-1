# Évaluation de conjugaison : C3 · L'imparfait (+ partir, savoir, mettre).
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
OUT = sys.argv[1]
CSS = load_css(sys.argv[2]) + """
table.conj { width: 100%; border-collapse: collapse; }
table.conj td, table.conj th { border: 1.2px solid #555; padding: 4px 8px; }
table.conj th { background: #eee; }
table.conj td.p { width: 90px; font-weight: 700; }
table.conj td.a { color: #c0392b; font-weight: 700; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 4px 22px; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px 14px; }
.it { display: flex; gap: 6px; align-items: baseline; }
.it .blank { flex: 1; min-width: 0; }
.e { display: inline-block; min-width: 46px; border-bottom: 1.5px dotted #222; }
.e.ans { color: #c0392b; font-weight: 700; border-bottom-color: #c0392b; }
"""
COMPS = [("Je connais la leçon : à quoi sert l’imparfait, son radical, ses terminaisons.", "1 · 3", "4"),
         ("Je trouve le radical de l’imparfait à partir de « nous » au présent.", "2", "3"),
         ("Je conjugue les verbes des trois groupes à l’imparfait.", "4", "3"),
         ("Je conjugue les verbes irréguliers à l’imparfait.", "5", "3"),
         ("J’applique les règles des verbes en -cer, -ger, -yer et -ier.", "6", "2"),
         ("J’utilise l’imparfait dans un texte et je transforme des phrases au passé.", "7 · 8", "5")]
def E(a, K): return f'<span class="e{" ans" if K else ""}">{a if K else ""}</span>'

def doc(K):
    h = head(K, CSS, "Évaluation de conjugaison · L’imparfait", "Français · Conjugaison · C3 · L’imparfait")
    h.append(comp_table(K, COMPS))

    h.append(sec(1, "La leçon", "2") + '<p class="consigne">Complète la leçon.' + pts(K, "0,25 point par case") + '</p>')
    h.append('<div class="bank">durent · nous · autrefois · présent · passé</div>')
    h.append('<p class="texte">L’imparfait est un temps du ' + B("passé", K) + '. Il sert à raconter des actions qui ' + B("durent", K) + '. On peut utiliser le mot « ' + B("autrefois", K) +
             ' » pour le conjuguer. À l’imparfait, le radical est le même que celui de ' + B("nous", K, "s") + ' au ' + B("présent", K) +
             '. Les terminaisons de tous les verbes sont : -ais, -ais, -' + B("ait", K, "s") + ', -' + B("ions", K, "s") + ', -iez, -' + B("aient", K, "s") + '.</p></section>')

    h.append(sec(2, "Trouve le radical", "3") + '<p class="consigne">Conjugue le verbe avec « nous » au présent, puis avec « je » à l’imparfait.' + pts(K, "0,25 point par case") + '</p>')
    rad = [("finir", "nous finissons", "je finissais"), ("vendre", "nous vendons", "je vendais"), ("prendre", "nous prenons", "je prenais"),
           ("faire", "nous faisons", "je faisais"), ("voir", "nous voyons", "je voyais"), ("partir", "nous partons", "je partais")]
    h.append('<table class="conj"><tr><th>Verbe</th><th>« nous » au présent</th><th>« je » à l’imparfait</th></tr>' +
             "".join(f'<tr><td class="p">{v}</td>' + "".join((f'<td class="a">{x}</td>' if K else '<td style="height:26px"></td>') for x in (a, b)) + '</tr>' for v, a, b in rad) + '</table>')
    if K: h.append('<p class="bareme">« faire » : nous faisons → je faisais (le radical est « fais- », même si on prononce [fə]). « voir » : nous voyons → je voyais (avec un y).</p>')
    h.append('</section>')

    h.append(sec(3, "Les terminaisons", "2") + '<p class="consigne">Complète avec la bonne terminaison de l’imparfait.' + pts(K, "0,25 point par verbe") + '</p>')
    te = [("je chant", "ais"), ("tu finiss", "ais"), ("il vend", "ait"), ("nous dis", "ions"), ("vous ten", "iez"), ("elles all", "aient"), ("on fais", "ait"), ("j’av", "ais")]
    h.append('<div class="grid4">' + "".join(f'<div>{a}{E(b, K)}</div>' for a, b in te) + '</div></section>')

    h.append(sec(4, "Les trois groupes", "3") + '<p class="consigne">Conjugue ces verbes à l’imparfait.' + pts(K, "1 point par verbe ; 0,5 point s’il y a une ou deux erreurs") + '</p>')
    pr = ["je", "tu", "il / elle / on", "nous", "vous", "ils / elles"]
    vb = {"jouer (1er groupe)": ["jouais", "jouais", "jouait", "jouions", "jouiez", "jouaient"],
          "grandir (2e groupe)": ["grandissais", "grandissais", "grandissait", "grandissions", "grandissiez", "grandissaient"],
          "partir (3e groupe)": ["partais", "partais", "partait", "partions", "partiez", "partaient"]}
    h.append('<table class="conj"><tr><th></th>' + "".join(f'<th>{v}</th>' for v in vb) + '</tr>' +
             "".join(f'<tr><td class="p">{p}</td>' + "".join((f'<td class="a">{vb[v][i]}</td>' if K else '<td style="height:24px"></td>') for v in vb) + '</tr>' for i, p in enumerate(pr)) + '</table>')
    if K: h.append('<p class="bareme">« jouer » : nous jouions, vous jouiez (i après le u, à ne pas oublier). « grandir » prend -iss- comme « finir ».</p>')
    h.append('</section>')

    h.append(sec(5, "Les verbes irréguliers", "3") + '<p class="consigne">Conjugue le verbe entre parenthèses à l’imparfait.' + pts(K, "0,25 point par verbe") + '</p>')
    irr = [("tu", "être", "étais"), ("nous", "avoir", "avions"), ("ils", "aller", "allaient"), ("vous", "faire", "faisiez"), ("je", "pouvoir", "pouvais"), ("elle", "venir", "venait"),
           ("nous", "vouloir", "voulions"), ("tu", "tenir", "tenais"), ("il", "savoir", "savait"), ("vous", "mettre", "mettiez"), ("elles", "prendre", "prenaient"), ("nous", "voir", "voyions")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{p} ({v}) →{B(a, K)}</div>' for p, v, a in irr) + '</div>')
    if K: h.append('<p class="bareme">savoir (nous savons → je savais) et mettre (nous mettons → je mettais) ne sont pas dans le tableau du cahier : ils suivent la même règle du radical de « nous ».</p>')
    h.append('</section>')

    h.append(sec(6, "Attention !", "2") + '<p class="consigne">Conjugue à l’imparfait. Pense aux règles des verbes en -cer, -ger, -yer et -ier.' + pts(K, "0,25 point par verbe") + '</p>')
    att = [("je", "lancer", "lançais"), ("nous", "lancer", "lancions"), ("il", "manger", "mangeait"), ("nous", "manger", "mangions"),
           ("nous", "nettoyer", "nettoyions"), ("vous", "essuyer", "essuyiez"), ("nous", "oublier", "oubliions"), ("vous", "étudier", "étudiiez")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{p} ({v}) →{B(a, K)}</div>' for p, v, a in att) + '</div>')
    if K: h.append('<p class="bareme">ç et e seulement devant a (je lançais, il mangeait) mais pas devant i (nous lancions, nous mangions) ; -yer garde le y ; -ier double le i avec nous et vous.</p>')
    h.append('</section>')

    h.append(sec(7, "Autrefois…", "2") + '<p class="consigne">Conjugue les verbes entre parenthèses à l’imparfait.' + pts(K, "0,25 point par verbe") + '</p>')
    h.append('<p class="texte">Autrefois, mon grand-père (habiter) ' + B("habitait", K) + ' à la campagne. Chaque matin, il (partir) ' + B("partait", K) + ' tôt aux champs. Ma grand-mère (savoir) ' +
             B("savait", K) + ' faire le pain et elle le (mettre) ' + B("mettait", K) + ' dans un grand four. Les enfants (aider) ' + B("aidaient", K) + ' leurs parents. Nous (lancer) ' +
             B("lancions", K) + ' des cailloux dans la rivière et vous (nager) ' + B("nagiez", K) + ' avec nous. Le soir, tout le monde (dire) ' + B("disait", K) + ' bonne nuit.</p></section>')

    h.append(sec(8, "Aujourd’hui → Autrefois", "3") + '<p class="consigne">Récris chaque phrase au passé, en commençant par « Autrefois ». Mets les verbes à l’imparfait.' + pts(K, "0,5 point par verbe") + '</p>')
    for q, a in [("Aujourd’hui, je prends le bus et je vais à l’école.", "Autrefois, je prenais le bus et j’allais à l’école."),
                 ("Aujourd’hui, nous voyageons en avion et nous partons loin.", "Autrefois, nous voyagions en avion et nous partions loin."),
                 ("Aujourd’hui, les enfants sont sages et ils obéissent.", "Autrefois, les enfants étaient sages et ils obéissaient.")]:
        h.append(f'<p style="margin:6px 0 0">{q}</p>' + ans(K, a))
    if K: h.append('<p class="bareme">« nous voyagions » : pas de e, car la terminaison commence par i.</p>')
    h.append('</section>')

    h.append(recap(K, COMPS)); h.append('</body></html>')
    return "".join(h).replace("Évaluation de grammaire", "Évaluation de conjugaison")

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
