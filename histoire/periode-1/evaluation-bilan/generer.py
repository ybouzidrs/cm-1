# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
# Évaluation bilan, difficulté moyenne : Mérovingiens et Carolingiens (séances 1, 2 et 3).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import css, B, pts, box, ans, relie, ex, head, grille, recap
OUT = sys.argv[1]
CSS = css(sys.argv[2])

COMPS = [("Je situe les grandes périodes et les grandes dates sur une frise.", "1", "3"),
         ("Je sais comment Clovis agrandit le royaume des Francs et devient chrétien.", "2", "3"),
         ("Je lis et je comprends un document historique.", "3", "3"),
         ("Je connais l’héritage des Mérovingiens.", "4", "2"),
         ("Je sais comment Charlemagne construit et gouverne son empire.", "5", "4"),
         ("J’explique pourquoi l’empire carolingien disparaît.", "6", "3"),
         ("Je connais le vocabulaire de la leçon.", "7", "2")]

def doc(K):
    h = head(K, CSS, "Évaluation bilan d’histoire · Mérovingiens et Carolingiens",
             "Histoire · Thème 1 · Le temps des rois · Bilan · Mérovingiens et Carolingiens")
    if not K: h.append(grille(COMPS))

    # 1 Frise
    h.append(ex(1, "Se repérer dans le temps", 3))
    h.append(f'<p class="consigne">a) Le Moyen Âge commence en {B("476", K, "s")}, avec la chute de l’Empire romain, et se termine en {B("1492", K, "s")}.{pts(K, "0,25 point par date")}</p>')
    h.append('<p class="consigne">b) Relie chaque date à l’événement qui lui correspond.' + pts(K, "0,5 point par liaison juste") + '</p>')
    h.append(relie(K, ["481", "496", "800", "843", "987"],
                   ["Charlemagne est couronné empereur à Rome.", "Hugues Capet devient roi de France.", "Clovis devient roi des Francs.",
                    "Le traité de Verdun partage l’empire en trois.", "Clovis est baptisé à Reims."],
                   {0: 2, 1: 4, 2: 0, 3: 3, 4: 1}, lw=70))
    h.append('</section>')

    # 2 Clovis
    h.append(ex(2, "Clovis, roi des Francs", 3))
    h.append('<p class="consigne">a) Complète le texte avec les mots de la liste.' + pts(K, "0,25 point par mot") + '</p>')
    h.append('<div class="bank">Reims · Francs · Mérovingiens · Tolbiac · Gaule · Rémi · 481 · Paris</div>')
    h.append('<p class="texte">En ' + B("481", K, "s") + ', Clovis devient roi des ' + B("Francs", K) + '. Il fait la guerre et conquiert presque toute la ' + B("Gaule", K) +
             '. Pendant la bataille de ' + B("Tolbiac", K) + ', il promet de devenir chrétien. Il est baptisé à ' + B("Reims", K) + ' par l’évêque ' + B("Rémi", K) +
             '. À sa mort, en 511, sa capitale est ' + B("Paris", K) + '. Il a fondé la dynastie des ' + B("Mérovingiens", K) + '.</p>')
    h.append('<p class="consigne" style="margin-top:6px">b) Quel peuple Clovis n’a-t-il pas conquis ? Pourquoi ?' + pts(K, "0,5 point pour le peuple, 0,5 point pour l’explication") + '</p>')
    h.append(ans(K, "Les Burgondes, car sa femme Clotilde est une princesse burgonde.", 1))
    h.append('</section>')

    # 3 Document
    h.append(ex(3, "Un document : le vase de Soissons", 3))
    h.append('<div class="doc">Après une bataille, les Francs partagent le butin à Soissons. Clovis demande qu’on lui donne en plus un grand vase pour le rendre à un évêque. '
             'Un soldat jaloux lève sa hache et frappe le vase en criant : « Tu n’auras rien d’autre que ce que le sort te donnera ! » '
             'Un an plus tard, Clovis passe ses guerriers en revue. Arrivé devant ce soldat, il lui fend la tête avec sa hache en disant : « C’est ainsi que tu as fait à Soissons avec le vase. »'
             '<div class="src">D’après Grégoire de Tours, évêque, Histoire des Francs, VI<sup>e</sup> siècle</div></div>')
    h.append('<ol class="alpha">'
             f'<li><span>a)</span><span>Qui a écrit ce texte ? {B("Grégoire de Tours (un évêque)", K, "l")} À quel siècle ? {B("au VI<sup>e</sup> siècle", K)}{pts(K, "0,25 + 0,25 point")}</span></li>'
             f'<li><span>b)</span><span>Dans quelle ville se passe le partage du butin ? {B("à Soissons", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>c)</span><span>Que fait le soldat ? {B("il brise (frappe) le vase avec sa hache", K, "l")}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>d)</span><span>Que fait Clovis un an plus tard ? {B("il tue le soldat avec sa hache", K, "l")}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>e)</span><span>Que nous apprend cette histoire sur Clovis ?{pts(K, "1 point")}</span></li></ol>')
    h.append(ans(K, "Clovis est un chef guerrier (un roi dur) qui veut être obéi de tous : personne ne doit lui désobéir.", 2))
    if K: h.append('<p class="bareme">Accepter toute réponse qui parle d’un roi autoritaire, qui se venge ou qui veut être respecté.</p>')
    h.append('</section>')

    # 4 Héritage
    h.append(ex(4, "L’héritage des Mérovingiens", 2))
    h.append('<p class="consigne">Coche la bonne réponse.' + pts(K, "0,5 point par question") + '</p>')
    qs = [("La loi salique dit que…", ["les filles ne peuvent pas hériter de la terre", "le roi doit être baptisé", "les comtes lèvent les impôts"], 0),
          ("Le prix du sang est…", ["un impôt pour l’armée", "une amende à payer après un crime", "le prix d’une épée"], 1),
          ("Le roi Dagobert a pour conseiller…", ["l’évêque Rémi", "saint Éloi", "le comte Eudes"], 1),
          ("Les « rois fainéants » laissent le pouvoir…", ["aux évêques", "aux Vikings", "aux maires du palais"], 2)]
    h.append('<div class="qcm">' + "".join(
        f'<div><div class="q">{"abcd"[i]}) {q}</div><div class="opts">' + "".join(f'<span>{box(K, j == k)} {o}</span>' for j, o in enumerate(opts)) + '</div></div>'
        for i, (q, opts, k) in enumerate(qs)) + '</div></section>')

    # 5 Charlemagne
    h.append(ex(5, "Charlemagne, un empereur", 4))
    h.append('<p class="consigne">a) Coche Vrai ou Faux.' + pts(K, "0,5 point par ligne") + '</p>')
    vf = [("Charlemagne est le fils de Pépin le Bref.", True, ""),
          ("Charlemagne devient roi des Francs en 481.", False, "En 768 (481 : Clovis)."),
          ("Le 25 décembre 800, Charlemagne est couronné empereur à Rome par le pape Léon III.", True, ""),
          ("La capitale de Charlemagne est Paris.", False, "C’est Aix-la-Chapelle."),
          ("Charlemagne impose la religion chrétienne aux peuples qu’il conquiert.", True, ""),
          ("Charlemagne meurt en 814 et son fils Louis le Pieux lui succède.", True, "")]
    h.append('<table class="vf"><tr><th style="text-align:left">Affirmation</th><th class="c">Vrai</th><th class="c">Faux</th></tr>')
    for t, v, why in vf:
        h.append(f'<tr><td>{t}{f"<br><span class=bareme>{why}</span>" if (K and why) else ""}</td><td class="c">{box(K, v)}</td><td class="c">{box(K, not v)}</td></tr>')
    h.append('</table>')
    h.append(f'<p class="consigne" style="margin-top:8px">b) Pour gouverner son empire, Charlemagne confie chaque région à un {B("comte", K)}, qui rend la justice et lève les impôts. '
             f'Les {B("missi dominici", K)} voyagent par deux pour le contrôler.{pts(K, "0,5 point par mot")}</p>')
    h.append('</section>')

    # 6 Fin de l'empire
    h.append(ex(6, "La fin de l’empire carolingien", 3))
    h.append('<div style="display:grid;grid-template-columns:230px 1fr;gap:16px;align-items:start">')
    h.append('<div><p class="consigne">a) Complète l’arbre.' + pts(K, "0,25 point par nom") + '</p><div class="tree">'
             '<div class="p">Pépin le Bref</div><div>↓</div>'
             f'<div class="p">{B("Charlemagne", K)}</div><div>↓</div>'
             f'<div class="p">{B("Louis le Pieux", K)}</div><div>↓</div>'
             '<div class="p" style="font-size:9.5pt">ses 3 fils : Charles le Chauve,<br>Lothaire, Louis le Germanique</div></div></div>')
    h.append('<div><ol class="alpha">'
             f'<li><span>b)</span><span>En 843, comment s’appelle le traité qui partage l’empire entre les trois fils ? {B("le traité de Verdun", K, "l")}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>c)</span><span>Qui devient roi en 987 ? {B("Hugues Capet", K, "l")}{pts(K, "0,5 point")}</span></li></ol>')
    h.append('<p class="consigne" style="margin-top:8px">d) Aux IX<sup>e</sup> et X<sup>e</sup> siècles, d’où viennent ces envahisseurs ? Écris nord, sud ou est.' + pts(K, "0,5 point par case") + '</p>')
    h.append('<table class="grid"><tr><th>Vikings</th><th>Sarrasins</th><th>Hongrois</th></tr><tr style="height:30px">'
             + "".join(f'<td style="text-align:center">{"<b class=ans>" + d + "</b>" if K else ""}</td>' for d in ["du nord", "du sud", "de l’est"]) + '</tr></table>')
    h.append('</div></div></section>')

    # 7 Vocabulaire
    h.append(ex(7, "Le vocabulaire", 2))
    h.append('<p class="consigne">Relie chaque mot à sa définition.' + pts(K, "0,5 point par liaison juste") + '</p>')
    h.append(relie(K, ["une monarchie", "une dynastie", "un traité", "un empereur"],
                   ["Une suite de rois d’une même famille.", "Celui qui gouverne un empire, un très grand territoire.",
                    "Un système où le pouvoir est entre les mains d’une seule personne, le roi.", "Un accord écrit entre plusieurs personnes ou pays."],
                   {0: 2, 1: 0, 2: 3, 3: 1}, lw=120))
    h.append('</section>')

    if K: h.append(recap(COMPS))
    else: h.append('<p class="foot">Relis bien tes réponses avant de rendre ta copie. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
