# Évaluation de niveau difficile : G3 formes de phrases, G5 groupe nominal, G6 types de phrases.
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
OUT = sys.argv[1]; CSS = load_css(sys.argv[2])
COMPS = [("G6 · G3 · Je reconnais à la fois le type et la forme d’une phrase.", "1", "3"),
         ("G6 · Je pose une question précise et j’exprime un ordre de plusieurs façons.", "2 · 3", "5,5"),
         ("G3 · Je transforme des phrases difficiles à la forme négative et je corrige les erreurs.", "4 · 5", "5"),
         ("G5 · J’analyse des groupes nominaux longs (nom noyau, expansions) et je les transforme.", "6 · 7", "6,5")]
def doc(K):
    h = head(K, CSS, "Évaluation de grammaire (niveau difficile) · Phrases et groupe nominal", "Français · Grammaire · G3 · G5 · G6 · Niveau difficile")
    if not K: h.append('<p style="margin:6px 0 0;font-weight:700">Cette évaluation est plus difficile : lis chaque consigne deux fois et relis tes réponses.</p>')
    h.append(comp_table(K, COMPS))
    # 1 type + forme
    h.append(sec(1, "Type et forme", "3") + '<p class="consigne">Pour chaque phrase, coche son <b>type</b> ET sa <b>forme</b>.' + pts(K, "0,5 point par ligne : le type et la forme doivent être justes tous les deux") + '</p>')
    rows = [("N’as-tu jamais vu la mer ?", 1, 1), ("Ne pas fumer.", 2, 1), ("Personne n’est venu ce matin.", 0, 1),
            ("Viens ici tout de suite.", 2, 0), ("Pourquoi ne manges-tu rien ?", 1, 1), ("Il reste encore du gâteau.", 0, 0)]
    h.append('<table class="grid"><tr><th style="text-align:left">Phrase</th><th class="c">déclarative</th><th class="c">interrogative</th><th class="c">injonctive</th><th class="c" style="border-left:2.5px solid #111">affirmative</th><th class="c">négative</th></tr>' +
             "".join(f'<tr><td>{p}</td>' + "".join(f'<td class="c">{box(K, j == t)}</td>' for j in range(3)) + "".join(f'<td class="c"{" style=\"border-left:2.5px solid #111\"" if j == 0 else ""}>{box(K, j == f)}</td>' for j in range(2)) + '</tr>' for p, t, f in rows) + '</table>')
    if K: h.append('<p class="bareme">Pièges : « Personne n’est venu » est négative même si « personne » est le sujet ; « Il reste encore du gâteau » est affirmative (« encore » n’est pas un adverbe de négation).</p>')
    h.append('</section>')
    # 2 questions
    h.append(sec(2, "Poser la bonne question", "3") + '<p>Phrase de départ : <b>Ton frère joue au tennis le samedi.</b></p>')
    h.append('<p class="consigne">a) Pose la question avec l’inversion verbe / sujet. Attention : le sujet est un nom, il faut ajouter un pronom.' + pts(K, "0,75 point") + '</p>' + ans(K, "Ton frère joue-t-il au tennis le samedi ?"))
    h.append('<p class="consigne">b) Pose une question dont la réponse est « le samedi ».' + pts(K, "0,75 point") + '</p>' + ans(K, "Quand ton frère joue-t-il au tennis ? (ou : Quand est-ce que ton frère joue au tennis ?)"))
    h.append('<p class="consigne">c) Écris la question qui correspond à chaque réponse.' + pts(K, "0,75 point par question") + '</p>')
    for r, a in [("— Je pars en Espagne cet été.", "Où pars-tu cet été ?"), ("— Parce que j’ai mal à la gorge.", "Pourquoi … ? (ex. : Pourquoi ne viens-tu pas à l’école ?)")]:
        h.append(f'<p style="margin:4px 0 0">{r}</p>' + ans(K, a))
    if K: h.append('<p class="bareme">a) Le « -t- » est nécessaire entre deux voyelles (joue-t-il) : retirer 0,25 point s’il manque. c) Toute question cohérente commençant par le bon mot interrogatif (Où…, Pourquoi…) est acceptée.</p>')
    h.append('</section>')
    # 3 injonctions
    h.append(sec(3, "Un ordre de plusieurs façons", "2,5") + '<p>Consigne à faire passer : <b>se laver les mains avant de manger</b>.</p>')
    h.append('<p class="consigne">a) Écris cette consigne de trois façons différentes.' + pts(K, "0,5 point par phrase") + '</p>')
    for lab, a in [("avec un verbe à l’impératif :", "Lave-toi les mains avant de manger."), ("avec un verbe à l’infinitif :", "Se laver les mains avant de manger."),
                   ("avec un verbe conjugué au présent :", "Il faut que tu te laves les mains avant de manger. (ou : Tu te laves les mains avant de manger.)")]:
        h.append(f'<p style="margin:4px 0 0">{lab}</p>' + ans(K, a))
    h.append('<p class="consigne">b) Transforme ces phrases en interdictions à l’impératif.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("Tu cours dans le couloir.", "Ne cours pas dans le couloir."), ("Vous touchez les tableaux.", "Ne touchez pas les tableaux.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    h.append('</section>')
    # 4 négations difficiles
    h.append(sec(4, "Des négations difficiles", "3,5") + '<p class="consigne">Écris chaque phrase à la forme négative en remplaçant les mots en gras par leur opposé. Attention : parfois, le mot en gras est le sujet.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("<b>Quelqu’un</b> a sonné à la porte.", "Personne n’a sonné à la porte."), ("<b>Tout</b> est prêt pour la fête.", "Rien n’est prêt pour la fête."),
                 ("J’ai <b>déjà</b> vu ce film.", "Je n’ai pas encore vu ce film."), ("Elle aime le lait <b>et</b> le chocolat.", "Elle n’aime ni le lait ni le chocolat."),
                 ("Il y a <b>encore</b> du pain.", "Il n’y a plus de pain."), ("Il a <b>toujours</b> un parapluie.", "Il n’a jamais de parapluie."),
                 ("J’ai trouvé <b>quelque chose quelque part</b>.", "Je n’ai rien trouvé nulle part.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    if K: h.append('<p class="bareme">Accepter « Il n’y a plus du pain » et « Il n’a jamais un parapluie » avec 0,25 point. Pour la dernière phrase, « Je n’ai rien trouvé » seul vaut 0,25 point.</p>')
    h.append('</section>')
    # 5 erreurs
    h.append(sec(5, "Corrige les erreurs", "1,5") + '<p class="consigne">À l’oral, on oublie souvent un adverbe de négation. Récris chaque phrase correctement à l’écrit.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("On a pas fini nos devoirs.", "On n’a pas fini nos devoirs."), ("Il veut jamais ranger sa chambre.", "Il ne veut jamais ranger sa chambre."), ("J’ai vu personne dans la cour.", "Je n’ai vu personne dans la cour.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    h.append('</section>')
    # 6 analyse GN
    h.append(sec(6, "Analyse un groupe nominal long", "3,5") + '<p>GN : <b>la petite maison en bois que mon père a construite</b></p>')
    h.append('<ol class="alpha">'
             f'<li><span>a)</span><span>Le déterminant : {B("la", K, "s")} · le nom noyau : {B("maison", K, "s")}{pts(K, "0,25 point par case")}</span></li>'
             f'<li><span>b)</span><span>L’adjectif : {B("petite", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>c)</span><span>Le complément du nom : {B("en bois", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>d)</span><span>La proposition : {B("que mon père a construite", K)} · son verbe conjugué : {B("a construite", K, "s")}{pts(K, "0,5 point par case")}</span></li>'
             f'<li><span>e)</span><span>Réduis ce GN au minimum : {B("la maison", K)}{pts(K, "0,5 point")}</span></li></ol>')
    h.append(f'<p class="consigne">f) Dans la phrase « <i>Le chien de mon oncle aboie.</i> », peut-on supprimer « chien » ? Explique.{pts(K, "0,5 point")}</p>')
    h.append(ans(K, "Non : « chien » est le nom noyau, c’est un des deux mots indispensables du GN (avec le déterminant). Sans lui, la phrase n’a plus de sens."))
    h.append('</section>')
    # 7 enrichir
    h.append(sec(7, "Enrichis les groupes nominaux", "3") + '<p class="consigne">a) Enrichis le GN <b>un chat</b> avec <u>en même temps</u> un adjectif, un complément du nom et une proposition.' + pts(K, "1,5 point : 0,5 point par enrichissement") + '</p>')
    h.append(ans(K, "un gros chat de gouttière qui dort sur le toit"))
    h.append('<p class="consigne">b) Dans ce texte, les GN sont trop pauvres. Récris-le en enrichissant chaque GN souligné de la manière indiquée.' + pts(K, "0,5 point par GN") + '</p>')
    h.append('<p style="margin:4px 0">« <u>Le garçon</u> (adjectif) regarde <u>la vitrine</u> (complément du nom). Il voit <u>un vélo</u> (proposition). »</p>')
    h.append(ans(K, "Le jeune garçon regarde la vitrine du magasin. Il voit un vélo qui brille.", 2))
    h.append('</section>')
    h.append(recap(K, COMPS)); h.append('</body></html>')
    return "".join(h)
open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
