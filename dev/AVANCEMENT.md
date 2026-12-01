# Registre d'avancement — Conseiller Taxe au Giga

Registre unique de ce qui reste à faire, à vérifier, à décider ou à surveiller (skill `passation`, posé le 01/12/2026 à la demande de Romain). Une ligne ne disparaît jamais : `fait …`, `abandonné : raison` ou `fusionné → ID` ; les lignes closes descendent dans `dev/AVANCEMENT-clos.md` à la clôture d'un lot. Le détail vit ailleurs, appelé par l'identifiant. Versions : `CHANGELOG.md` (pas d'étiquette git).

Priorités : P0 sécurité ou perte, P1 fausse un montant ou une décision, P2 fiabilité, P3 confort, P4 à l'occasion, V veille.

## Carte des fichiers

| Fichier ou dossier | Rôle |
|---|---|
| `dev/AVANCEMENT.md` | source : ce registre |
| `dev/AVANCEMENT-clos.md` | archive : lignes closes du registre |
| `dev/contexte.md` | source : contexte (savoir, état, décisions, pièges) |
| `CLAUDE.md` | source : reprise et règles du dépôt |
| `dev/lots/` | détail : cahiers des lots |
| `conseiller.js` | source : le Conseiller |
| `conseiller.user.js`, `bookmarklet.txt`, `bookmarklet-auto.txt`, `index.html` | source générée par `dev/outils/build.py` |
| `dev/outils/` | outils (construction, captures, contrôle navigateur, `passation.sh`, `verifier-memoires.sh`, hook de commit) |
| `dev/tests/`, `dev/veille/`, `dev/sim/` | source : tests, veille du jeu, simulations |
| `dev/page-install.html`, `captures/`, `polices/` | source : page d'installation et ses ressources |
| `CHANGELOG.md`, `README.md`, `SECURITY.md`, `renovate.json`, `ruff.toml`, `.github/`, `.gitignore`, `passation.conf` | source : dépôt, historique et CI |

## Lots

| Lot | Items | Type et relecture | Fichiers | Prérequis | Statut |
|---|---|---|---|---|---|
| C1 | CON-5, CON-6, CON-7 | mineur, dépendances : auteur | `renovate.json`, `.github/`, `dev/tests/` | — | fait 01/12 : Renovate configuré (`renovate.json`), demande n° 16 fusionnée ; arrivé : `dev/contexte.md` |

## Lignes

| ID | P | Nature | Ligne | Gain | Qui | Coût | Lot | Dép. | Statut |
|---|---|---|---|---|---|---|---|---|---|
| CON-1 | P4 | panneau | Deux onglets ouverts s'écrasent leur compteur de clics (audit du 05/11) | — | — | — | — | — | ouverte : limite assumée |
| CON-2 | P4 | veille | La relance horaire de secours de la veille peut faire une requête juste après un échec (audit du 05/11) | — | — | — | — | — | ouverte : limite assumée |
| CON-3 | P4 | panneau | Lecture de la boutique non mise en cache, ≈ 1.4 ms/s (audit du 05/11) | — | — | — | — | — | ouverte : limite assumée |
| CON-4 | P4 | simulation | `dev/sim/presence.py` modélise encore l'ancienne règle des absences (avant v2.46) | simulation fidèle | Claude | ≈ 30 min | — | — | ouverte |
| CON-5 | V | dépendances | Geste à risque : Renovate fusionne seul (tests verts, hors 17 h 25 – 18 h 30, actions et dépendances de test non majeures, versions de plus de 7 jours). Décidé par Romain le 01/12. Effet possible : une mise à jour piégée ou cassante arrive sur `main` sans relecture. Signal : un test qui casse après une fusion de Renovate, ou un paquet retiré pour compromission. Porteurs : `renovate.json`, app Renovate du compte. Revenir : retirer la règle `automerge` de `renovate.json` | zéro clic par mois | — | — | C1 | — | ouverte : en veille tant que la fusion automatique tient |
| CON-6 | V | sécurité | Geste à risque : « Dependabot security updates » et leur regroupement coupés le 01/12 (accord de Romain), Renovate proposant les correctifs. Effet possible : si Renovate s'arrête, plus de correctif proposé d'office (les alertes restent). Signal : une alerte de faille sans demande « [SECURITY] » de Renovate. Porteur : Settings › Advanced Security. Revenir : rallumer le réglage | pas de doublon | — | — | C1 | — | ouverte : en veille |
| CON-8 | P2 | dépendances | Constater le premier passage de Renovate (issue « Dependency Dashboard » ou demande de mise à jour) : aucun passage visible 1 h 25 après l'arrivée de `renovate.json` (01/12 vers 19 h 35) | CON-5 et CON-6 ne valent que si Renovate tourne | Claude | ≈ 5 min | — | — | ouverte : relire les issues à la prochaine reprise |
