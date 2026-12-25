# Atelier d'évaluations : plan de l'application web

Version 1 du plan, décembre 2026. Ce plan est à valider avant le début du développement.

## 1. Les choix faits ensemble

| Question | Choix |
|---|---|
| Pour qui ? | La famille et les collègues (invités), et aussi des inconnus qui s'inscrivent |
| Modèle économique | Hybride : un accès gratuit limité, un accès offert aux invités, des formules payantes plus tard |
| Modèle de Claude | Claude Opus 5.6, la meilleure qualité |
| Évaluations | Privées par défaut, avec une banque commune où chacun peut partager les siennes |

## 2. Les types de comptes

| Compte | Qui ? | Comment on l'obtient | Évaluations par mois |
|---|---|---|---|
| **Découverte** | Toute personne qui s'inscrit | Inscription libre avec vérification de l'e-mail | 3 (à ajuster) |
| **Invité** | La famille et les collègues | Un code d'invitation créé par l'administrateur | 30, offertes par toi (à ajuster) |
| **Abonné** (phase 3) | Les enseignants qui paient | Paiement en ligne ou activation manuelle | Selon la formule |
| **Administrateur** | Toi | — | Illimité |

- **Un crédit = une génération** : une évaluation, une variante ou une modification importante. Les petites corrections pourront compter pour un demi-crédit.
- **La banque commune est gratuite** : consulter, imprimer et télécharger une évaluation partagée ne coûte rien. Seule une variante générée à partir d'elle consomme un crédit. Cela réduit aussi tes dépenses.

## 3. Les fonctions

### Pour tous les enseignants
- **Connexion par e-mail** avec un lien magique, sans mot de passe. La connexion Google est en option.
- **Interface en français et en arabe** (de droite à gauche).
- **Création d'une évaluation à partir des photos d'une leçon** :
  - pays : Tunisie (de la 1re année de base au baccalauréat, avec les sections) ou France (du CP à la Terminale) ;
  - réglages : matière, langue de l'évaluation et difficulté ;
  - résultat : un sujet et un corrigé séparés, un barème sur 20 et une grille de compétences.
- **Variantes** (plus facile, plus difficile, autre version) et modifications demandées en une phrase.
- **Téléchargement en PDF**, avec le sujet et le corrigé dans des fichiers séparés.
- **Historique personnel** conservé sur le serveur et accessible depuis n'importe quel appareil.
- **Compteur de crédits** restants pour le mois.

### La banque commune
- **Partage** : un bouton « Partager dans la banque » sur chaque évaluation. L'auteur peut l'afficher sous son nom ou de façon anonyme.
- **Recherche** par pays, classe, matière, langue et mots-clés.
- **Utilisation** : ouvrir, imprimer, copier dans son espace, ou créer une variante (1 crédit).
- **Ce qui est partagé** : seulement le texte de l'évaluation. Les photos des leçons ne sont jamais conservées, par respect des droits des manuels et des cahiers.
- **Signalement** d'une évaluation incorrecte ou inappropriée, et masquage par l'administrateur.

### Pour toi (administrateur)
- **Gestion des comptes** : liste des utilisateurs, type de compte, crédits restants, blocage ou déblocage.
- **Codes d'invitation** : création de codes (par exemple « FAMILLE-2027 »), avec un nombre d'utilisations et une date limite.
- **Ajustements** : réglage des quotas par type de compte ou par personne, et ajout de crédits à la main.
- **Tableau de bord des dépenses** : nombre d'évaluations et coût réel en dollars, par jour, par personne et au total.
- **Plafond global mensuel** (par exemple 50 $) : au-delà, seuls les invités et l'administrateur peuvent encore générer.
- **Modération** de la banque commune.

## 4. Protection contre les abus (inscriptions libres)
- **Vérification de l'e-mail** obligatoire avant la première génération.
- **Anti-robots** invisible (Cloudflare Turnstile) sur l'inscription.
- **Limites d'usage** : une génération à la fois par personne, et un nombre maximum de générations par heure.
- **Photos** limitées en nombre (8 au maximum) et en taille, et réduites avant l'envoi.
- **Plafond global** de dépenses (voir ci-dessus) et **crédits Anthropic prépayés** : la facture ne peut jamais dépasser ce que tu as mis.

## 5. Architecture technique

| Élément | Service | Rôle | Coût au départ |
|---|---|---|---|
| Site et serveur | **Next.js** (TypeScript) hébergé sur **Vercel** | Les pages, l'appel à Claude, la création des PDF | Gratuit (voir la remarque ci-dessous) |
| Comptes et données | **Supabase** | Connexion par e-mail, base de données, sécurité ligne par ligne | Gratuit jusqu'à 50 000 utilisateurs actifs par mois |
| Intelligence | **API Claude** (`claude-opus-5-6`) | Lecture des photos et rédaction des évaluations | Payé à l'usage |
| Anti-robots | Cloudflare Turnstile | Protection de l'inscription | Gratuit |
| Code | GitHub (ce dépôt) | Historique et déploiement automatique | Gratuit |

**Ce qui change par rapport à l'application actuelle :**
- **Clé API** : elle est gardée sur le serveur et n'arrive jamais dans le navigateur.
- **Affichage progressif** : l'évaluation s'affiche au fur et à mesure qu'elle est rédigée, car une génération peut durer une à deux minutes.
- **Format strict** : on impose à Claude un format de réponse précis (le même JSON qu'aujourd'hui), ce qui évite les réponses incomplètes.
- **Modèle de secours** : si Claude refuse exceptionnellement une demande, un autre modèle prend le relais automatiquement.
- **Données** : avec Claude Opus 5.6, le compte API conserve les échanges 30 jours. C'est le réglage standard.

**Remarque sur Vercel** : l'offre gratuite est réservée à un usage non commercial. Dès que des abonnements payants existeront (phase 3), il faudra passer à l'offre Pro (environ 20 $ par mois) ou changer d'hébergeur.

## 6. Les coûts

**Le coût de Claude** est d'environ **0,15 à 0,25 $ par évaluation**, soit environ **0,5 à 0,8 DT**. C'est une estimation, qui dépend du nombre de photos et de la longueur de l'évaluation. Le tableau de bord donnera le coût réel dès les premiers essais.

| Exemple d'usage par mois | Coût approximatif de Claude |
|---|---|
| 5 invités × 20 évaluations | 15 à 25 $ |
| 50 comptes Découverte × 3 évaluations | 25 à 40 $ |
| Total | **40 à 65 $ par mois**, à limiter avec le plafond global |

**Les autres coûts :**
- **Hébergement et base de données** : 0 $ au départ.
- **Nom de domaine** : 10 à 20 € par an, en option.
- **Hébergement en phase 3** : Vercel Pro (environ 20 $ par mois).

**Conséquence pour les prix** : avec Opus, une formule payante doit compter environ 0,6 DT de coût par évaluation, plus les frais de paiement. Par exemple, une formule à 40 évaluations par mois coûte environ 25 DT en Claude. On fixera les prix en phase 3, à partir des coûts réels mesurés.

## 7. Paiement (phase 3)
- **Stripe** n'accepte pas les commerçants établis en Tunisie.
- **Pour les paiements en dinars**, il existe des solutions tunisiennes de paiement en ligne (par exemple Konnect, Flouci ou Paymee). Leurs conditions sont à vérifier au moment de l'intégration.
- **Pour commencer simplement**, l'activation peut être manuelle : l'enseignant paie par virement ou par D17, et tu actives sa formule depuis la page administrateur. Le paiement automatique viendra ensuite.

## 8. Aspects juridiques
- **Avant l'ouverture au public**, il faudra une page de conditions d'utilisation et une politique de confidentialité, en français et en arabe.
- **En Tunisie**, la loi de 2004 sur la protection des données personnelles s'applique, avec une déclaration auprès de l'INPDP. Je peux rédiger un premier jet des textes, mais il faudra les faire vérifier.
- **Données collectées au minimum** : e-mail, nom affiché et évaluations. Les photos ne sont pas conservées.

## 9. Les étapes

| Phase | Contenu | Résultat |
|---|---|---|
| **1. Le cœur** | Connexion par e-mail, génération avec Opus, sujet et corrigé, variantes, historique, PDF, français et arabe, Tunisie et France | Toi et ta famille l'utilisez en ligne |
| **2. L'ouverture** | Inscriptions libres, crédits et quotas, codes d'invitation, page administrateur, tableau de bord des coûts, banque commune, anti-abus, pages légales | Ouverture aux collègues et aux inconnus |
| **3. Le payant** | Formules d'abonnement, activation manuelle puis paiement en ligne, passage à Vercel Pro | Revenus pour couvrir les coûts |

**Ce que tu devras faire toi-même** (je te guiderai pas à pas) :
1. Créer un compte **Anthropic Console** (platform.claude.com), acheter des crédits prépayés (par exemple 20 $) et fixer une limite mensuelle.
2. Créer un compte **Supabase** et un projet.
3. Créer un compte **Vercel** et le relier à ton dépôt GitHub.
4. Copier les clés directement dans les réglages de Vercel, jamais dans la conversation.
