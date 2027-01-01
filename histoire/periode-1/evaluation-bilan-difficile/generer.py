# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
# Évaluation bilan, difficile : Mérovingiens et Carolingiens (séances 1, 2 et 3).
# Les outils communs sont dans ../evaluation-bilan/commun.py.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evaluation-bilan"))
from commun import css, B, pts, box, ans, ex, head, grille, recap
OUT = sys.argv[1]
CSS = css(sys.argv[2])

COMPS = [("Je range des événements dans l’ordre, je trouve leur siècle et je calcule des durées.", "1", "4"),
         ("Je connais l’histoire de Clovis et je repère des erreurs.", "2", "3"),
         ("J’analyse des documents historiques.", "3", "4"),
         ("Je compare Clovis et Charlemagne.", "4", "4"),
         ("J’explique par écrit pourquoi l’empire carolingien disparaît.", "5", "3"),
         ("Je connais le vocabulaire et les personnages de la leçon.", "6", "2")]

def doc(K):
    h = head(K, CSS, "Évaluation bilan d’histoire (difficile) · Mérovingiens et Carolingiens",
             "Histoire · Thème 1 · Le temps des rois · Bilan niveau difficile")
    if not K: h.append(grille(COMPS))

    # 1 Temps
    h.append(ex(1, "Se repérer dans le temps", 4))
    h.append('<p class="consigne">a) Numérote ces événements de 1 (le plus ancien) à 8 (le plus récent).' + pts(K, "0,25 point par numéro juste") + '</p>')
    evs = [("Traité de Verdun", 6), ("Clovis devient roi des Francs", 2), ("Hugues Capet devient roi", 8), ("Chute de l’Empire romain", 1),
           ("Charlemagne couronné empereur", 5), ("Baptême de Clovis", 3), ("Siège de Paris par les Vikings", 7), ("Pépin le Bref devient roi", 4)]
    h.append('<div class="frise">' + "".join(f'<div><span>{t}</span><span class="num">{"<span class=ans>" + str(n) + "</span>" if K else ""}</span></div>' for t, n in evs) + '</div>')
    if K: h.append('<p class="bareme">Ordre : 476 chute de Rome · 481 Clovis roi · 496 baptême · 751 Pépin le Bref · 800 Charlemagne empereur · 843 Verdun · 885 siège de Paris · 987 Hugues Capet.</p>')
    h.append('<p class="consigne">b) Écris en chiffres romains le siècle de chaque date. <span style="font-weight:400">(Rappel : le IX<sup>e</sup> siècle va de 801 à 900.)</span>' + pts(K, "0,25 point par siècle") + '</p>')
    h.append('<table class="grid" style="text-align:center"><tr><th>496 : baptême de Clovis</th><th>800 : Charlemagne empereur</th><th>843 : traité de Verdun</th><th>987 : Hugues Capet</th></tr><tr style="height:30px">'
             + "".join(f'<td>{"<b class=ans>" + s + "</b>" if K else ""}</td>' for s in ["V<sup>e</sup> siècle", "VIII<sup>e</sup> siècle", "IX<sup>e</sup> siècle", "X<sup>e</sup> siècle"]) + '</tr></table>')
    if K: h.append('<p class="bareme">Piège : 800 est la dernière année du VIII<sup>e</sup> siècle (701 à 800).</p>')
    h.append('<ol class="alpha" style="margin-top:8px">'
             f'<li><span>c)</span><span>Combien d’années séparent le baptême de Clovis (496) du couronnement de Charlemagne (800) ? {B("800 − 496 = 304 ans", K, "l")}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>d)</span><span>Les Carolingiens règnent de 751 à 987. Pendant combien d’années ? {B("987 − 751 = 236 ans", K, "l")}{pts(K, "0,5 point")}</span></li></ol>')
    h.append('</section>')

    # 2 Erreurs
    h.append(ex(2, "Le texte plein d’erreurs", 3))
    h.append('<p class="consigne">Ce résumé contient <u>6 erreurs</u>. Souligne-les, puis écris la bonne réponse en dessous.' + pts(K, "0,5 point par erreur trouvée et corrigée") + '</p>')
    errs = [("476", "481"), ("y compris le royaume des Burgondes", "sauf le royaume des Burgondes"), ("Soissons", "Tolbiac"),
            ("le pape", "l’évêque"), ("Aix-la-Chapelle", "Paris"), ("Carolingiens", "Mérovingiens")]
    E = lambda i: f'<u class="ans">{errs[i][0]}</u> <span class="ans">[{errs[i][1]}]</span>' if K else errs[i][0]
    h.append(f'<div class="doc err">En {E(0)}, Clovis devient roi des Francs. Il conquiert toute la Gaule, {E(1)}. '
             f'Pendant la bataille de {E(2)}, contre les Alamans, il promet de devenir chrétien s’il gagne. Il est baptisé à Reims par {E(3)} Rémi. '
             f'À sa mort, en 511, sa capitale est {E(4)}. Il a fondé la dynastie des {E(5)}.</div>')
    if not K: h.append('<div class="lines"><div class="line"></div><div class="line"></div><div class="line"></div></div>')
    h.append('</section>')

    # 3 Documents
    h.append(ex(3, "Analyser des documents", 4))
    h.append('<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">')
    h.append('<div class="doc"><b class="t">Document 1</b>« Le jour de la Nativité du Seigneur, à Rome, alors que le roi se relevait de sa prière devant l’autel, le pape Léon lui posa une couronne sur la tête, et tout le peuple romain l’acclama : « À Charles, couronné par Dieu, grand et pacifique empereur des Romains, vie et victoire ! » »'
             '<div class="src">D’après les Annales royales des Francs, IX<sup>e</sup> siècle</div></div>')
    h.append('<div class="doc"><b class="t">Document 2</b>« Nous voulons que nos envoyés parcourent tout notre empire. Qu’ils vérifient si les comtes rendent bien la justice, s’ils protègent les églises, les veuves et les orphelins, et s’ils obéissent aux ordres de l’empereur. Qu’ils nous rapportent tout ce qu’ils ont vu. »'
             '<div class="src">D’après un texte de loi de Charlemagne (un capitulaire), 802</div></div></div>')
    h.append('<ol class="alpha">'
             f'<li><span>a)</span><span>Document 1 : quel événement est raconté ? Donne la date précise (jour, mois, année), le lieu et le nom de celui qui pose la couronne.{pts(K, "0,25 point par élément : événement, date, lieu, personne")}</span></li></ol>')
    h.append(ans(K, "Le couronnement de Charlemagne comme empereur, le 25 décembre 800 (jour de Noël, la Nativité), à Rome, par le pape Léon III.", 1))
    h.append('<ol class="alpha">'
             f'<li><span>b)</span><span>Cite deux attributs impériaux que porte un empereur. {B("la couronne, le sceptre (le manteau pourpre)", K, "l")}{pts(K, "0,5 point par attribut")}</span></li>'
             f'<li><span>c)</span><span>Document 2 : comment appelle-t-on ces « envoyés » ? {B("les missi dominici", K, "l")} Que doivent-ils vérifier ?{pts(K, "0,5 point pour le nom, 0,5 point pour ce qu’ils vérifient")}</span></li></ol>')
    h.append(ans(K, "Ils vérifient que les comtes rendent bien la justice, protègent les églises et les plus faibles, et obéissent à l’empereur.", 1))
    h.append(f'<ol class="alpha"><li><span>d)</span><span>D’après toi, pourquoi Charlemagne a-t-il besoin de ces envoyés ?{pts(K, "1 point")}</span></li></ol>')
    h.append(ans(K, "Son empire est immense : il ne peut pas être partout. Il doit contrôler les comtes pour être sûr qu’ils obéissent et gouvernent bien en son nom.", 2))
    h.append('</section>')

    # 4 Comparer
    h.append(ex(4, "Comparer Clovis et Charlemagne", 4))
    h.append('<p class="consigne">Complète le tableau.' + pts(K, "0,5 point par case") + '</p>')
    rows = [("Sa dynastie", "les Mérovingiens", "les Carolingiens"),
            ("Son titre le plus élevé", "roi des Francs", "empereur"),
            ("Sa capitale", "Paris", "Aix-la-Chapelle"),
            ("L’homme d’Église qui joue un grand rôle dans sa vie", "l’évêque Rémi (il le baptise)", "le pape Léon III (il le couronne)")]
    h.append('<table class="grid"><tr><th style="width:36%"></th><th>Clovis</th><th>Charlemagne</th></tr>' + "".join(
        f'<tr style="height:32px"><td><b>{r}</b></td><td>{"<span class=ans>" + a + "</span>" if K else ""}</td><td>{"<span class=ans>" + b + "</span>" if K else ""}</td></tr>' for r, a, b in rows) + '</table>')
    h.append('</section>')

    # 5 Rédaction
    h.append(ex(5, "J’explique", 3))
    h.append('<p class="consigne">En quelques phrases (5 lignes environ), explique pourquoi l’empire carolingien disparaît. Utilise au moins trois de ces mots : '
             '<i>Louis le Pieux · comtes · traité de Verdun · Vikings · piller · Hugues Capet</i>.' + pts(K, "voir la grille ci-dessous") + '</p>')
    if K:
        h.append(ans(K, "Exemple : Après la mort de Charlemagne, son fils Louis le Pieux est moins fort : les comtes lui obéissent moins et des peuples se révoltent. "
                     "En 843, par le traité de Verdun, ses trois fils se partagent l’empire. Aux IX<sup>e</sup> et X<sup>e</sup> siècles, les Vikings, les Sarrasins et les Hongrois attaquent pour piller. "
                     "Les comtes se défendent seuls avec leurs propres armées et le roi perd son pouvoir. En 987, Hugues Capet devient roi : c’est la fin des Carolingiens."))
        h.append('<p class="bareme">0,75 point par idée : un empereur plus faible (Louis le Pieux, comtes moins obéissants) · le partage de Verdun en 843 · les invasions pour piller · les comtes plus puissants et le roi affaibli (jusqu’à Hugues Capet en 987). '
                 'Retirer 0,5 point au plus si moins de trois mots de la liste sont utilisés.</p>')
    else:
        h.append('<div class="lines">' + '<div class="line"></div>' * 6 + '</div>')
    h.append('</section>')

    # 6 Vocabulaire et personnages
    h.append(ex(6, "Vocabulaire et personnages", 2))
    h.append(f'<ol class="alpha"><li><span>a)</span><span>Explique avec tes mots ce qu’est une <b>dynastie</b>.{pts(K, "0,5 point")}</span></li></ol>')
    h.append(ans(K, "Une suite de rois (souverains) d’une même famille, comme les Mérovingiens ou les Carolingiens.", 1))
    h.append(f'<ol class="alpha"><li><span>b)</span><span>Explique pourquoi le royaume des Francs est une <b>monarchie</b>.{pts(K, "0,5 point")}</span></li></ol>')
    h.append(ans(K, "Parce que le pouvoir est entre les mains d’une seule personne : le roi.", 1))
    h.append('<ol class="alpha">'
             f'<li><span>c)</span><span>Je suis comte de Paris. En 885, j’ai défendu la ville contre les Vikings, puis je suis devenu roi. Qui suis-je ? {B("Eudes", K)}{pts(K, "0,5 point")}</span></li>'
             f'<li><span>d)</span><span>J’étais maire du palais. En 751, j’ai pris la place du dernier roi mérovingien. Qui suis-je ? {B("Pépin le Bref", K)}{pts(K, "0,5 point")}</span></li></ol>')
    h.append('</section>')

    if K: h.append(recap(COMPS))
    else: h.append('<p class="foot">Prends ton temps, relis tes phrases et vérifie tes calculs. Bon courage !</p>')
    h.append('</body></html>')
    return "".join(h)

open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
