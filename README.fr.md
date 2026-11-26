<p align="center">
  <img src="https://raw.githubusercontent.com/manny-ruesch/jobdeck/main/docs/assets/noir-webling-demo.gif" width="760" alt="JobDeck Command Center">
</p>

<h1 align="center">JobDeck</h1>

<p align="center">
  <b>Toute recherche d'emploi. N'importe quel LLM. Zéro clé d'API requise.</b><br>
  Un centre de commandement privé et local pour votre recherche d'emploi avec scan direct des ATS, détection des emplois fantômes, scoring de profil, et génération native de PDF compatibles ATS.
</p>

<p align="center">
  <img src="https://github.com/manny-ruesch/jobdeck/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11+-blue.svg" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License MIT">
  <img src="https://img.shields.io/badge/tests-218%2B-success.svg" alt="218+ tests">
</p>

<p align="center">
  <a href="README.md">English</a> | Français
</p>

## Démarrage en 60 secondes

**Option A (Temporaire / Pour essayer) :**
```bash
uvx --from git+https://github.com/manny-ruesch/jobdeck jobdeck serve
```

**Option B (Installation & Configuration) :**
```bash
pipx install git+https://github.com/manny-ruesch/jobdeck
jobdeck init
jobdeck doctor
jobdeck serve
```

Sur **Windows**, vous pouvez lancer `start_command_center.bat` une fois installé.
Pour les utilisateurs **Docker**, consultez la section [Auto-hébergement sur un NAS ou VPS](#auto-hébergement-sur-un-nas-ou-vps-docker) ci-dessous.

## Pourquoi JobDeck ?

- **Mode Zéro Clé d'API :** Utilisez votre abonnement existant ChatGPT, Claude ou Gemini. De simples copier-coller suffisent. Si une réponse du LLM est coupée, JobDeck récupère automatiquement les offres manquantes au prompt suivant.
- **Sources Intégrées** : **11 moteurs natifs (Ashby, Greenhouse, Lever, SmartRecruiters, Workable, WTTJ, Remotive, WWR, Jobicy, HN, Adzuna) + plus de 50 portails d'entreprises configurés**. Découvre automatiquement les portails ATS directs des entreprises avec `jobdeck discover`. Identifie les emplois fantômes/republiés, met en évidence vos lacunes de compétences avec `jobdeck radar`, et cible vos relations avec `jobdeck referrals`.
- **Interface Web Locale Autonome (`:5070`) + Moteur PDF ATS Natif :** Un Kanban complet à 4 colonnes et un tableau triable, entièrement propulsés par une base de données SQLite locale. Génère des PDF 100/100 compatibles ATS nativement en Python—sans aucune dépendance LaTeX ou Node.

| Trackers SaaS (29$–49$/mois) | Suites CLI Orientées Agents | **JobDeck (MIT, Local)** |
|:---|:---|:---|
| Enfermement dans un abonnement | Nécessite une clé d'API développeur payante | **Aucun abonnement, utilisez l'interface que vous payez déjà** |
| UI SaaS, aucune possession locale | Wrappers CLI / Markdown | **Vraie Interface Web Locale (Kanban/Tableau, SQLite)** |
| Formatage IA basique / Docx | Dépendances LaTeX / Node / Pandoc | **Moteur PDF ATS natif A4, Zéro-LaTeX** |
| Emplois technologiques génériques | Orienté métiers de la tech | **Universel (Tech, Infirmier, Finance, Légal, etc.)** |
| Récence des offres opaque | Vérification coûteuse en tokens | **Détection ATS anti-offres fantômes sans tokens** |

## Zéro Clé d'API : Utilisez l'abonnement que vous payez déjà

La plupart des outils demandent une clé d'API, qui est un produit distinct payé à l'usage. **Le Mode Manuel** ne le fait pas.

```
  scan boards ─▶ trie avec VOTRE profil ─▶ lot de 10 offres devient UN prompt
                                                        │
        scores, raisons, pitchs  ◀─ collez le JSON ◀─ collez le prompt dans ChatGPT / Claude / Gemini
```

Cliquez sur **Exporter le lot pour mon LLM** et copiez le prompt. Collez-le dans le chat que vous utilisez déjà (fonctionne aussi depuis votre téléphone), puis collez la réponse JSON en retour dans JobDeck. L'outil ne se connecte jamais à vos comptes et ne touche jamais à votre session. Si la réponse est coupée, l'outil conserve chaque entrée terminée et construit un prompt de suivi pour **seulement les offres manquantes**.

## Conçu pour toute recherche d'emploi (pas seulement la tech)

Vos données personnelles vivent dans un seul fichier `profile.yaml` : rôles ciblés, séniorité, télétravail ou sur site, régions éligibles, langues, salaire minimum, entreprises à éviter, et vos propres règles strictes. Le même moteur, pour différentes personnes :

```yaml
search:                                    # un infirmier à Lyon                      # un ingénieur automation en télétravail
  titles: {primary: [infirmier, IDE]}      #   ...                                    #   [automation engineer, revops]
  work_mode: {remote: any, cities: [Lyon]} #                                          #   {remote: required}
```

Une faute de frappe comme `seniorty` est rejetée avec une suggestion, jamais ignorée silencieusement. Chaque score est justifié.

## CV ATS en 1 clic, Lettre de motivation & Introductions

Pour chaque offre qualifiée, le Command Center génère des documents prêts à envoyer directement sur votre Bureau :

- **CV 100/100 Adapté aux ATS (`cv_tailor.py`)** : Flux de lecture linéaire et strict (compatible avec les parseurs Workday, Greenhouse, Lever, Ashby, Taleo), avec alignement automatique des mots-clés de l'offre. Auto-audit ATS intégré et aucun fait inventé.
- **Lettre de motivation exécutive (`cover_letter_generator.py`)** : Adaptée aux défis opérationnels de l'entreprise et rendue sous forme d'un PDF vectoriel A4 épuré.
- **Introductions (Warm Intros) (`jobdeck referrals`)** : Croise votre `Connections.csv` local pour trouver des cibles d'introduction.
- **Intelligence Marché** : Lancez `jobdeck radar` pour une analyse des écarts lexicaux inter-offres, ou `jobdeck discover` pour sonder des sources ATS directes.

## Sources supportées

| Source | Type | Clé d'API | Télétravail uniquement | Idéal pour | Statut |
|---|---|---|---|---|---|
| **Remotive** (`remotive`) | par mot-clé | aucune | oui | emplois en télétravail, tech et non-tech | ✅ inclus |
| **Adzuna** (`adzuna`) | par mot-clé | clé gratuite | non | sur site et télétravail, nombreux pays | ✅ inclus |
| **Greenhouse** (`greenhouse`) | portails d'entreprise | aucune | non | suivi d'employeurs spécifiques | ✅ inclus |
| **Ashby** (`ashby`) | portails d'entreprise | aucune | non | scaleups IA, SaaS modernes & PME | ✅ inclus |
| **Lever** (`lever`) | portails d'entreprise | aucune | non | scaleups & portails ATS directs | ✅ inclus |
| **SmartRecruiters** (`smartrecruiters`) | portails d'entreprise | aucune | non | portails ATS européens & entreprise | ✅ inclus |
| **Workable** (`workable`) | portails d'entreprise | aucune | non | startups en forte croissance & PME | ✅ inclus |
| **Welcome to the Jungle** (`wttj`) | par mot-clé | aucune | non | scaleups françaises & européennes | ✅ inclus |
| **We Work Remotely** (`wwr`) | flux RSS | aucune | oui | programmation & ops à l'international | ✅ inclus |
| **Jobicy** (`jobicy`) | flux JSON | aucune | oui | sélection d'opportunités en télétravail | ✅ inclus |
| **Hacker News** (`hn`) | threads fondateurs | aucune | non | startups YC & recrutements en direct | ✅ inclus |
| La vôtre | plugin | toute | tout | n'importe quoi avec une API ou un flux | 🧩 [~30 lignes](docs/ADD_A_SOURCE.md) |
| Scrapers LinkedIn | furtif | aucune | non | | ⚠️ exclus : sur opt-in, vérifiez leurs CGU |

Si une source tombe en panne, cela ne bloque jamais les autres, et `jobdeck doctor` vous dira laquelle et pourquoi.

## Utilisez n'importe quel LLM

| Vous avez | Choisissez | Coût |
|---|---|---|
| Un **abonnement** ChatGPT, Claude ou Gemini | `manual` | ce que vous payez déjà |
| Une clé **Gemini** | `gemini` | palier gratuit ou paiement à l'usage |
| Une clé OpenAI, OpenRouter, Groq ou Mistral | `openai`, `openrouter`, `groq`, `mistral` | paiement à l'usage |
| Une clé d'API **Anthropic** | `anthropic` | paiement à l'usage |
| Un ordinateur avec un bon CPU ou GPU | `ollama` (local, gratuit, privé) | électricité |

Les noms des modèles évoluent vite, aucun n'est codé en dur : `jobdeck init` sélectionne un modèle récent compatible avec votre clé, et `jobdeck doctor` vous avertit si un modèle est retiré et par quoi le remplacer. Avertissement : un palier API gratuit peut utiliser vos prompts pour améliorer les produits du fournisseur. Lisez leurs conditions, ou utilisez `ollama` pour une confidentialité totale.

## Auto-hébergement sur un NAS ou VPS (Docker)

```bash
git clone https://github.com/manny-ruesch/jobdeck && cd jobdeck
echo "JOBDECK_TOKEN=$(python3 -c 'import secrets;print(secrets.token_urlsafe(32))')" > .env
docker compose run --rm command-center jobdeck init     # une seule fois : répond à 4 questions
docker compose up -d                                    # Command Center sur http://127.0.0.1:5070
```

Le port est restreint à `127.0.0.1` par conception. Pour y accéder depuis l'extérieur, utilisez un reverse proxy HTTPS ou un réseau privé comme Tailscale, ne l'exposez jamais directement. Conservez le volume de données sur un **disque local**, pas un partage SMB/NFS (SQLite n'aime pas les systèmes de fichiers réseau).

## Confidentialité & Sécurité

- **Stockage Strictement Local :** Votre CV, vos coordonnées, vos notes et l'intégralité de la base SQLite restent exclusivement sur votre machine.
- **Identifiants Sécurisés :** Les clés d'API vivent dans un fichier `.env` local lisible par vous seul. Elles sont masquées à la saisie et ne sont jamais écrites dans `profile.yaml` ni affichées par `jobdeck doctor`.
- **Interface Réseau Protégée :** `jobdeck serve` refuse d'écouter au-delà de `127.0.0.1` sans jeton d'accès (`JOBDECK_TOKEN`). Générez-en un de manière sécurisée avec `jobdeck token`.
- **Zéro Télémétrie Applicative :** L'application ne contient absolument aucun pistage, aucune statistique, et ne postule pas automatiquement à votre place. (Note : l'interface Web locale récupère ses assets d'affichage—Google Fonts, Mermaid.js et GSAP—depuis des CDN publics).

## Contribution

Les rapports de bugs, nouvelles sources et traductions sont les bienvenus : voir [CONTRIBUTING.md](CONTRIBUTING.md). La première contribution la plus simple est une source : [docs/ADD_A_SOURCE.md](docs/ADD_A_SOURCE.md).
Un problème de sécurité ? Merci de lire [SECURITY.md](SECURITY.md) en premier. Distribué sous la [Licence MIT](LICENSE).

<p align="center"><sub>Fait avec une araignée nommée Noir Webling. 🕷️</sub></p>