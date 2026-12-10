# Mathématiques · Période 1

## Évaluation : les nombres décimaux (manuel, pages 34 à 43)

Dossier `evaluation-decimaux/` :
- `evaluation-sujet.pdf` : le sujet pour l'élève (3 pages A4, noté sur 20, avec la grille de compétences)
- `evaluation-corrige.pdf` : le corrigé et le barème pour l'enseignant (3 pages A4), séparé du sujet
- les versions `.html` des deux documents et `generer.py`, le script qui les produit (il reprend les styles de `sciences/periode-1/evaluation/generer.py`)

Contenu : fraction décimale → nombre décimal, décompositions, valeur des chiffres, écrire les nombres en chiffres, = ou ≠, la demi-droite graduée (lire et placer), encadrer à l'unité et au dixième près, comparer, et un focus final sur l'exercice 23 page 43 (ordonner dans l'ordre croissant et décroissant).

## Fiche complémentaire : focus exercice 23

Dans `evaluation-decimaux/` : `focus-ex23-exercices.pdf` et `focus-ex23-corrige.pdf` (2 pages chacun, sur 12), produits par `generer-focus.py`. Trois exercices pour ordonner des nombres décimaux (croissant, décroissant, problème de saut en longueur), chacun avec des questions où l'élève justifie ses comparaisons.

## Évaluation 2 : les nombres décimaux

Dossier `evaluation-decimaux-2/` : même structure que la première évaluation (pages 34 à 43, sur 20, 3 pages A4), avec d'autres nombres. Le focus sur l'exercice 23 ajoute deux questions de justification (l'erreur d'Emma : « 0,16 > 0,6 », et comparer 3,09 et 3,1).

## Évaluation : multiplier par 10, 100, 20, 200, 50, 500… (pages 52-53)

Dossier `evaluation-multiplication/` : sujet (3 pages A4) et corrigé (4 pages A4) séparés, notée sur 30 (note sur 20 = note sur 30 × 2 ÷ 3). Multiplier par 10 et 100, la chaîne des multiplications, le nombre manquant, multiplier par 20, 50 et 500 en écrivant les étapes, calcul rapide, compléter les multiplications, le tableau × 50 / × 500, décomposer (× 21, × 31, × 51), quatre problèmes, puis la multiplication posée par un nombre à un chiffre et à trois chiffres, avec deux problèmes.

## Évaluation de géométrie : droites perpendiculaires et parallèles (pages 122 et 124)

Dossier `evaluation-droites/` : sujet et corrigé séparés (4 pages A4 chacun), notée sur 20. Les figures sont tracées avec des angles exacts pour que l'élève vérifie avec l'équerre et la règle sur la feuille imprimée (imprimer à 100 %, sans « ajuster à la page »). Vocabulaire, perpendiculaires ou non (6 figures), parallèles ou non (6 figures), lire une figure, tracer une perpendiculaire passant par un point (sur la droite et hors de la droite), tracer une parallèle en deux étapes, vrai ou faux, et une justification.

## Évaluation 2 de géométrie : droites perpendiculaires et parallèles

Dossier `evaluation-droites-2/` : même leçon, autres figures et autres questions (sujet et corrigé de 4 pages A4 chacun, sur 20). Imprimer à 100 %.

Pour refaire les PDF d'une évaluation : `python3 <dossier>/generer.py <dossier> sciences/periode-1/evaluation/generer.py`, puis `node outils/pdf.js <dossier> evaluation-sujet evaluation-corrige`.

## Évaluation de géométrie : axes de symétrie et figures (pages 126 et 134)

Dossier `evaluation-symetrie/` : sujet et corrigé séparés (4 pages A4 chacun), notée sur 20. Vocabulaire, axe de symétrie ou pas (6 figures), nombre d'axes (carré, rectangle, triangle équilatéral, losange, trapèze, quadrilatère quelconque), figures symétriques ou pas, compléter par symétrie sur quadrillage (5 mm), décrire une figure codée, associer figures et descriptions, construire un carré, ses diagonales et le cercle passant par ses sommets. Imprimer à 100 %.

## Évaluation de géométrie : les solides (page 154)

Dossier `evaluation-solides/` : sujet et corrigé séparés (4 pages A4 chacun), notée sur 20. Vocabulaire (sommet, arête, face, volume), nommer 6 solides, faces qui sont des polygones ou non, objets du quotidien, tableau faces / arêtes / sommets / forme des faces (cube, pavé droit, pyramide, tétra'aide), « Qui suis-je ? », tracer les arêtes cachées, patrons du cube (vérifiés par simulation du pliage dans `generer.py`).
