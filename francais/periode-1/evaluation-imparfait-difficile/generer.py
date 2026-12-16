# Évaluation de conjugaison (niveau difficile) : C3 · L'imparfait.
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
.it { display: flex; gap: 6px; align-items: baseline; }
.it .blank { flex: 1; min-width: 0; }
.doc { border: 1.5px solid #555; border-radius: 8px; padding: 6px 12px; background: #fafafa; line-height: 1.8; }
"""
COMPS = [("Je reconnais l’infinitif d’un verbe conjugué à l’imparfait.", "1", "2"),
         ("Je trouve le radical de l’imparfait, même pour des verbes difficiles.", "2", "3"),
         ("J’applique les règles des verbes en -cer, -ger, -yer et -ier.", "3 · 5", "5"),
         ("Je distingue le présent et l’imparfait.", "4", "2"),
         ("Je conjugue les verbes irréguliers à l’imparfait.", "6", "3"),
         ("Je transforme un texte et j’écris un texte à l’imparfait.", "7 · 8", "5")]

def doc(K):
    h = head(K, CSS, "Évaluation de conjugaison (niveau difficile) · L’imparfait", "Français · Conjugaison · C3 · L’imparfait · Niveau difficile")
    if not K: h.append('<p style="margin:6px 0 0;font-weight:700">Cette évaluation est plus difficile : pense toujours à « nous » au présent pour trouver le radical, et relis-toi.</p>')
    h.append(comp_table(K, COMPS))

    h.append(sec(1, "Retrouve l’infinitif", "2") + '<p class="consigne">Écris l’infinitif de chaque verbe.' + pts(K, "0,25 point par verbe") + '</p>')
    inf = [("nous peignions", "peindre"), ("ils buvaient", "boire"), ("tu écrivais", "écrire"), ("vous lisiez", "lire"),
           ("elle connaissait", "connaître"), ("je dormais", "dormir"), ("nous croyions", "croire"), ("ils prenaient", "prendre")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{a} →{B(b, K)}</div>' for a, b in inf) + '</div></section>')

    h.append(sec(2, "Des radicaux difficiles", "3") + '<p class="consigne">Conjugue avec « nous » au présent, puis avec « je » à l’imparfait.' + pts(K, "0,25 point par case") + '</p>')
    rad = [("boire", "nous buvons", "je buvais"), ("écrire", "nous écrivons", "j’écrivais"), ("lire", "nous lisons", "je lisais"),
           ("peindre", "nous peignons", "je peignais"), ("connaître", "nous connaissons", "je connaissais"), ("croire", "nous croyons", "je croyais")]
    h.append('<table class="conj"><tr><th>Verbe</th><th>« nous » au présent</th><th>« je » à l’imparfait</th></tr>' +
             "".join(f'<tr><td class="p">{v}</td>' + "".join((f'<td class="a">{x}</td>' if K else '<td style="height:26px"></td>') for x in (a, b)) + '</tr>' for v, a, b in rad) + '</table></section>')

    h.append(sec(3, "Quatre verbes à surveiller", "3") + '<p class="consigne">Conjugue ces verbes à l’imparfait.' + pts(K, "0,75 point par verbe ; 0,25 point s’il y a une ou deux erreurs") + '</p>')
    pr = ["je", "tu", "il / elle", "nous", "vous", "ils / elles"]
    vb = {"placer": ["plaçais", "plaçais", "plaçait", "placions", "placiez", "plaçaient"],
          "ranger": ["rangeais", "rangeais", "rangeait", "rangions", "rangiez", "rangeaient"],
          "payer": ["payais", "payais", "payait", "payions", "payiez", "payaient"],
          "remercier": ["remerciais", "remerciais", "remerciait", "remerciions", "remerciiez", "remerciaient"]}
    h.append('<table class="conj"><tr><th></th>' + "".join(f'<th>{v}</th>' for v in vb) + '</tr>' +
             "".join(f'<tr><td class="p">{p}</td>' + "".join((f'<td class="a">{vb[v][i]}</td>' if K else '<td style="height:24px"></td>') for v in vb) + '</tr>' for i, p in enumerate(pr)) + '</table>')
    if K: h.append('<p class="bareme">Pièges : ç et e seulement devant a (plaçaient, rangeaient) ; payer garde son y (nous payions) ; remercier double le i (nous remerciions, vous remerciiez).</p>')
    h.append('</section>')

    h.append(sec(4, "Présent ou imparfait ?", "2") + '<p class="consigne">Ces formes se ressemblent beaucoup. Coche le temps de chaque verbe.' + pts(K, "0,25 point par ligne") + '</p>')
    h.append(tick(K, [("nous crions", 0), ("nous criions", 1), ("vous voyiez", 1), ("vous voyez", 0), ("nous payons", 0), ("nous payions", 1), ("ils finissaient", 1), ("ils finissent", 0)],
                  ["présent", "imparfait"], first="Verbe"))
    h.append('</section>')

    h.append(sec(5, "Chasse aux erreurs", "2") + '<p class="consigne">Ces verbes devraient être à l’imparfait. Corrige ceux qui sont faux. Si le verbe est juste, écris « juste ».' + pts(K, "0,25 point par ligne") + '</p>')
    err = [("je mangais", "je mangeais"), ("nous mangeions", "nous mangions"), ("il commencait", "il commençait"), ("nous oublions", "nous oubliions"),
           ("vous essuiez", "vous essuyiez"), ("ils finisaient", "ils finissaient"), ("tu fesais", "tu faisais"), ("nous étions", "juste")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{a} →{B(b, K)}</div>' for a, b in err) + '</div></section>')

    h.append(sec(6, "Les verbes irréguliers", "3") + '<p class="consigne">Conjugue le verbe entre parenthèses à l’imparfait.' + pts(K, "0,25 point par verbe") + '</p>')
    irr = [("tu", "partir", "partais"), ("nous", "savoir", "savions"), ("ils", "mettre", "mettaient"), ("vous", "devoir", "deviez"), ("je", "sortir", "sortais"), ("nous", "prendre", "prenions"),
           ("vous", "dire", "disiez"), ("elle", "pouvoir", "pouvait"), ("nous", "voir", "voyions"), ("vous", "rire", "riiez"), ("ils", "aller", "allaient"), ("j’", "être", "étais")]
    h.append('<div class="grid2">' + "".join(f'<div class="it">{p} ({v}) →{B(a, K)}</div>' for p, v, a in irr) + '</div>')
    if K: h.append('<p class="bareme">« rire » : nous rions au présent → vous riiez à l’imparfait (deux i, comme crier).</p>')
    h.append('</section>')

    h.append(sec(7, "Récris le texte à l’imparfait", "2,5") + '<p class="consigne">Récris ce texte en commençant par « Autrefois ». Mets les 10 verbes à l’imparfait.' + pts(K, "0,25 point par verbe") + '</p>')
    h.append('<div class="doc">Le dimanche, ma famille part à la montagne. Nous mangeons au chalet et nous commençons une partie de cartes. Mon frère essuie la vaisselle et ma sœur étudie ses leçons. Mes parents disent que nous faisons trop de bruit, mais ils rient avec nous. Je vois les étoiles et je m’endors.</div>')
    h.append(ans(K, "Autrefois, le dimanche, ma famille partait à la montagne. Nous mangions au chalet et nous commencions une partie de cartes. Mon frère essuyait la vaisselle et ma sœur étudiait ses leçons. Mes parents disaient que nous faisions trop de bruit, mais ils riaient avec nous. Je voyais les étoiles et je m’endormais.", 6))
    h.append('</section>')

    h.append(sec(8, "À toi d’écrire", "2,5") + '<p class="consigne">Écris un petit texte de 5 phrases qui commence par « <i>Quand j’étais petit(e), …</i> ». Utilise 5 verbes différents à l’imparfait, dont <u>un verbe en -ger ou -cer</u> et <u>un verbe irrégulier</u>. Souligne tes verbes.' + pts(K, "0,5 point par verbe juste et souligné") + '</p>')
    h.append(ans(K, "Réponse personnelle. Exemple : Quand j’étais petite, j’habitais près de la mer. Je nageais tous les jours. Mon père faisait des châteaux de sable. Nous mangions des glaces. Le soir, je lisais des histoires.<br><span class=\"bareme\">Vérifier : 5 verbes différents, terminaisons de l’imparfait justes, au moins un verbe en -ger / -cer avec le bon e ou ç, au moins un verbe irrégulier. Retirer 0,5 point si l’une des deux contraintes manque.</span>", 6))
    h.append('</section>')

    h.append(recap(K, COMPS)); h.append('</body></html>')
    return "".join(h).replace("Évaluation de grammaire", "Évaluation de conjugaison")

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
