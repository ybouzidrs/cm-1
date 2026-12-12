# Évaluation 2 (niveau habituel) : G3 formes de phrases, G5 groupe nominal, G6 types de phrases.
# Usage : python3 generer.py <dossier de sortie> <chemin de sciences/periode-1/evaluation/generer.py (styles communs)>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
OUT = sys.argv[1]; CSS = load_css(sys.argv[2])
COMPS = [("G6 · Je reconnais les types de phrases (déclarative, interrogative, injonctive).", "1", "3"),
         ("G6 · Je sais poser une question de plusieurs façons et donner un ordre.", "2 · 3", "5"),
         ("G3 · Je reconnais les formes de phrases (affirmative, négative, exclamative).", "4", "2"),
         ("G3 · Je passe de la forme affirmative à la forme négative, et inversement.", "5 · 6", "4,5"),
         ("G5 · Je reconnais le groupe nominal, son nom noyau et ses enrichissements.", "7 · 8", "5,5")]
def doc(K):
    h = head(K, CSS, "Évaluation 2 de grammaire · Phrases et groupe nominal", "Français · Grammaire · G3 · G5 · G6 · Évaluation 2")
    h.append(comp_table(K, COMPS))
    h.append(sec(1, "Les types de phrases", "3") + '<p class="consigne">Coche le type de chaque phrase.' + pts(K, "0,5 point par phrase") + '</p>')
    h.append(tick(K, [("Quand commence le spectacle ?", 1), ("Mon grand-père habite à la campagne.", 0), ("Éteignez les lumières.", 2),
                      ("Ne pas jeter de papiers par terre.", 2), ("Est-ce que ton chien aime l’eau ?", 1), ("Les feuilles tombent en automne.", 0)],
                  ["déclarative", "interrogative", "injonctive"]) + '</section>')
    h.append(sec(2, "Poser une question", "3") + '<p>Phrase de départ : <b>Vous partez en voyage demain.</b></p>')
    h.append('<p class="consigne">Transforme cette phrase en question de trois façons différentes.' + pts(K, "1 point par question") + '</p>')
    for lab, a in [("a) avec « est-ce que » :", "Est-ce que vous partez en voyage demain ?"), ("b) avec l’inversion verbe / sujet :", "Partez-vous en voyage demain ?"),
                   ("c) avec un mot interrogatif :", "Quand partez-vous en voyage ? (ou : Où partez-vous demain ?)")]:
        h.append(f'<p style="margin:6px 0 0">{lab}</p>' + ans(K, a))
    h.append('</section>')
    h.append(sec(3, "Donner un ordre", "2") + '<p class="consigne">a) Transforme ces phrases en phrases injonctives, avec un verbe à l’impératif.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("Tu mets ton manteau.", "Mets ton manteau."), ("Nous traversons la rue.", "Traversons la rue.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    h.append('<p class="consigne">b) Écris la première étape d’une recette avec un verbe à l’infinitif.' + pts(K, "0,5 point") + '</p>' + ans(K, "Mélanger la farine et le sucre. (toute phrase avec un verbe à l’infinitif)"))
    h.append(f'<p class="consigne">c) À l’oral, l’intonation d’une phrase injonctive est {B("descendante", K)}.{pts(K, "0,5 point")}</p></section>')
    h.append(sec(4, "Les formes de phrases", "2") + '<p class="consigne">Coche la forme de chaque phrase.' + pts(K, "0,5 point par phrase") + '</p>')
    h.append(tick(K, [("Quel magnifique arc-en-ciel !", 2), ("Le bus n’est pas encore arrivé.", 1), ("Nina adore les mathématiques.", 0), ("Je n’ai rien oublié.", 1)],
                  ["affirmative", "négative", "exclamative"]) + '</section>')
    h.append(sec(5, "À la forme négative", "3") + '<p class="consigne">Écris chaque phrase à la forme négative. Remplace les mots en gras par leur opposé.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("Je lis un livre.", "Je ne lis pas de livre."), ("J’entends <b>quelqu’un</b>.", "Je n’entends personne."), ("Il a <b>tout</b> compris.", "Il n’a rien compris."),
                 ("Elle va <b>quelque part</b>.", "Elle ne va nulle part."), ("Tu manges <b>encore</b> des bonbons.", "Tu ne manges plus de bonbons."), ("Nous jouons <b>toujours</b> dehors.", "Nous ne jouons jamais dehors.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    if K: h.append('<p class="bareme">Accepter « Je ne lis pas un livre. » et « Tu ne manges plus des bonbons. » (le passage de « un / des » à « de » n’est pas dans la leçon).</p>')
    h.append('</section>')
    h.append(sec(6, "À la forme affirmative", "1,5") + '<p class="consigne">Écris ces phrases à la forme affirmative.' + pts(K, "0,5 point par phrase") + '</p>')
    for q, a in [("Il ne voit personne.", "Il voit quelqu’un."), ("Je ne vais nulle part.", "Je vais quelque part."), ("Elle n’a jamais peur.", "Elle a toujours peur.")]:
        h.append(f'<div class="field">{q} →{B(a, K)}</div>')
    h.append('</section>')
    h.append(sec(7, "Le groupe nominal", "3") + '<p class="consigne">Écris le nom noyau, puis coche ce qui l’enrichit.' + pts(K, "0,25 point pour le nom noyau, 0,25 point pour l’enrichissement") + '</p>')
    gn = [("une robe rouge", "robe", 0), ("la tasse de café", "tasse", 1), ("le garçon qui court", "garçon", 2), ("un beau jardin fleuri", "jardin", 0),
          ("le sac à dos", "sac", 1), ("la chanson que j’écoute", "chanson", 2)]
    h.append('<table class="grid"><tr><th style="text-align:left">Groupe nominal</th><th class="c">Nom noyau</th><th class="c">adjectif(s)</th><th class="c">complément du nom</th><th class="c">proposition</th></tr>' +
             "".join(f'<tr><td>{g}</td><td class="c {"ans" if K else ""}">{n if K else ""}</td>' + "".join(f'<td class="c">{box(K, j == k)}</td>' for j in range(3)) + '</tr>' for g, n, k in gn) + '</table></section>')
    h.append(sec(8, "Le GN dans la phrase", "2,5") + '<p class="consigne">a) Recopie le groupe nominal sujet de chaque phrase, puis écris son nom noyau.' + pts(K, "0,25 point pour le GN, 0,25 point pour le nom noyau") + '</p>')
    for q, g, n in [("Le petit chat de ma voisine dort au soleil.", "Le petit chat de ma voisine", "chat"), ("Une énorme vague renverse le bateau.", "Une énorme vague", "vague"),
                    ("Les enfants qui jouent au ballon crient.", "Les enfants qui jouent au ballon", "enfants")]:
        h.append(f'<p style="margin:6px 0 0">{q}</p><div class="field">GN sujet :{B(g, K)} nom noyau :{B(n, K, "s")}</div>')
    h.append(f'<p class="consigne" style="margin-top:6px">b) Enrichis le GN <b>une maison</b> avec un complément du nom : {B("une maison en bois / une maison de campagne", K)}{pts(K, "1 point")}</p></section>')
    h.append(recap(K, COMPS)); h.append('</body></html>')
    return "".join(h)
open(os.path.join(OUT, "evaluation-sujet.html"), "w").write(doc(False))
open(os.path.join(OUT, "evaluation-corrige.html"), "w").write(doc(True))
