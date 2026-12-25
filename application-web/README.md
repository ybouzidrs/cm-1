# Atelier d'évaluations : application web (phase 1)

Les enseignants se connectent avec leur adresse e-mail et déposent les photos d'une leçon. Claude (Sonnet 5.6 ou Opus 5.6, selon la classe) prépare une évaluation sur 20 avec son corrigé, que l'on peut imprimer ou enregistrer en PDF. L'application gère la Tunisie (de la 1re année de base au baccalauréat) et la France, avec une interface en français ou en arabe. Les évaluations peuvent être rédigées en français, en arabe ou en anglais.

Le plan complet est dans [PLAN.md](PLAN.md).

## Ce que contient la phase 1

- **Connexion sans mot de passe** : on reçoit par e-mail un lien et un code à 6 chiffres. Le code fonctionne même si l'e-mail est ouvert sur un autre appareil.
- **Accès sur liste** : seules les adresses inscrites dans `ALLOWED_EMAILS` peuvent créer des évaluations.
- **Création d'une évaluation** à partir de photos (8 au maximum). On choisit le pays, la classe, la section, la matière, la langue et la difficulté.
- **Deux modèles pour maîtriser les coûts** : voir « Choix du modèle » ci-dessous.
- **Variantes** (plus facile, plus difficile, autre version) et modification demandée en une phrase.
- **Historique personnel**, conservé dans Supabase et protégé ligne par ligne : chacun ne voit que ses propres évaluations.
- **Impression et PDF** : une page d'impression propre pour le sujet et une pour le corrigé, avec « Enregistrer au format PDF » dans la fenêtre d'impression.
- **Suivi** : chaque génération est notée dans un journal (modèle, nombre de jetons, coût estimé), avec une limite de générations par heure.

Les photos ne sont jamais conservées.

## Mise en route, pas à pas

Compte environ 30 minutes. Garde les clés pour toi : ne les colle jamais dans une conversation ni dans le code.

### 1. Anthropic Console : la clé pour Claude

1. Va sur **platform.claude.com** et crée un compte. C'est un compte distinct de ton abonnement claude.ai.
2. Dans **Billing**, achète des crédits prépayés, par exemple 20 $. Dans **Limits**, fixe une limite mensuelle.
3. Dans **API Keys**, crée une clé nommée « atelier-evaluations ». Copie-la : c'est la valeur `ANTHROPIC_API_KEY`.

### 2. Supabase : les comptes et la base de données

1. Va sur **supabase.com**, crée un compte, puis un projet (région : Europe, par exemple Frankfurt ou Paris). Choisis un mot de passe de base de données solide et garde-le.
2. Dans **SQL Editor > New query**, colle tout le contenu de [`supabase/schema.sql`](supabase/schema.sql), puis clique sur **Run**.
3. Dans **Project Settings > API**, copie :
   - **Project URL**, qui devient `NEXT_PUBLIC_SUPABASE_URL` ;
   - la clé **anon / public**, qui devient `NEXT_PUBLIC_SUPABASE_ANON_KEY`.
4. Dans **Authentication > Emails > Templates > Magic Link**, remplace le contenu par ce modèle :

   ```html
   <h2>Atelier d'évaluations</h2>
   <p>Ton code de connexion : <b style="font-size:22px;letter-spacing:3px">{{ .Token }}</b></p>
   <p>Ou clique ici : <a href="{{ .SiteURL }}/auth/confirm?token_hash={{ .TokenHash }}&type=email">Se connecter</a></p>
   <p dir="rtl">رمز الدخول: <b>{{ .Token }}</b></p>
   ```

   Fais de même pour le modèle **Confirm signup**.
5. **L'envoi des e-mails** : le service d'envoi intégré à Supabase est très limité (peu d'e-mails par heure, et parfois seulement vers les adresses de l'équipe du projet). Il suffit pour tes premiers essais avec ta propre adresse. Avant d'inviter ta famille, branche un service d'envoi dans **Authentication > Emails > SMTP Settings**, par exemple Resend ou Brevo, qui ont des offres gratuites. Je t'aiderai pour cette étape.

### 3. Vercel : la mise en ligne

1. Va sur **vercel.com** et crée un compte avec ton compte GitHub.
2. Clique sur **Add New > Project**, choisis le dépôt **cm-1** et, dans **Root Directory**, indique `application-web`.
3. Dans **Environment Variables**, ajoute ces variables :

   | Nom | Valeur |
   |---|---|
   | `NEXT_PUBLIC_SUPABASE_URL` | l'URL du projet Supabase |
   | `NEXT_PUBLIC_SUPABASE_ANON_KEY` | la clé anon de Supabase |
   | `ANTHROPIC_API_KEY` | la clé Anthropic |
   | `ALLOWED_EMAILS` | ton e-mail, puis ceux de la famille, séparés par des virgules |
   | `MAX_GENERATIONS_PER_HOUR` | `15` |
   | `MODELE_PAR_DEFAUT` | `auto` (facultatif) |
   | `EFFORT_OPUS` / `EFFORT_SONNET` | `high` (facultatif) |

4. Clique sur **Deploy**. Vercel te donne une adresse du type `https://atelier-evaluations.vercel.app`.
5. Retourne dans Supabase, **Authentication > URL Configuration**, et mets cette adresse dans **Site URL**.

### 4. Premier essai

Ouvre l'adresse Vercel, connecte-toi avec ton e-mail et crée une évaluation avec une ou deux photos. Pour ajouter quelqu'un, modifie `ALLOWED_EMAILS` dans Vercel, puis clique sur **Redeploy**.

## Choix du modèle

Sonnet 5.6 coûte environ deux fois moins cher qu'Opus 5.6. L'application choisit le modèle à chaque génération :

| Situation | Modèle |
|---|---|
| Création ou variante, primaire (1re à 6e année de base, CP à CM2) | Sonnet |
| Création ou variante, collège, lycée, baccalauréat | Opus |
| Modification demandée en une phrase (« remplace l'exercice 3 ») | Sonnet |
| L'enseignant a choisi « Qualité : Standard » | Sonnet |
| L'enseignant a choisi « Qualité : Supérieure » | Opus |

- **Choix de l'enseignant** : il est enregistré avec l'évaluation et réutilisé pour ses variantes.
- **Affichage** : le modèle qui a rédigé chaque évaluation apparaît dans l'historique, et le journal `generations` note le coût de chaque génération.
- **Réglages dans Vercel** (sans toucher au code) :
  - `MODELE_PAR_DEFAUT=opus` ou `sonnet` impose un seul modèle partout, quel que soit le choix de l'enseignant. C'est pratique pour comparer.
  - `EFFORT_OPUS` et `EFFORT_SONNET` (`low`, `medium` ou `high`) règlent la profondeur de réflexion de chaque modèle. Un cran plus bas coûte moins cher.
- **Refus exceptionnel** : avec chacun des deux modèles, l'API bascule alors automatiquement vers le modèle de secours qui convient.

**Coût estimé d'une évaluation** : environ 0,08 à 0,15 $ avec Sonnet, et 0,15 à 0,30 $ avec Opus.

## Pour les développeurs

```bash
cd application-web
cp .env.example .env.local   # puis remplis les valeurs
npm install
npm run dev                  # http://localhost:3000
npm run typecheck
```

| Fichier | Rôle |
|---|---|
| `app/api/generate/route.ts` | Contrôle de l'accès et des limites, construction de la demande, envoi progressif (NDJSON), enregistrement |
| `lib/models.ts` | Le choix du modèle (Sonnet ou Opus), les réglages et les prix utilisés pour le journal des coûts |
| `lib/claude.ts` | L'appel à Claude (le modèle choisi) : sortie JSON imposée par un schéma, réflexion adaptative, modèle de secours côté serveur (`fallbacks: "default"`) |
| `lib/prompt.ts` | Les consignes données à Claude (programmes tunisien et français, langue, difficulté) et le schéma JSON |
| `lib/catalog.ts` | Les classes, sections, matières et textes de l'interface (français et arabe) |
| `lib/sheet.ts` | La mise en page de la feuille (sujet et corrigé), partagée entre l'atelier et la page d'impression |
| `supabase/schema.sql` | Les tables et les règles de sécurité ligne par ligne |
