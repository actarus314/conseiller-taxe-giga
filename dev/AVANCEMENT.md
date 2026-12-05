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
| CON-8 | P2 | dépendances | Constater le premier passage de Renovate (issue « Dependency Dashboard » ou demande de mise à jour) : aucun passage visible 1 h 25 après l'arrivée de `renovate.json` (01/12 vers 19 h 35) | CON-5 et CON-6 ne valent que si Renovate tourne | Claude | ≈ 5 min | — | — | fait 04/12 : premier passage vu le 04/12 vers 5 h 20, après la réinstallation de l'app par Romain (ticket « Dependency Dashboard » n° 18, demandes n° 19 et n° 20) |
| CON-9 | P2 | dépendances | Traiter les demandes de Renovate (Romain, 04/12 vers 5 h 16) : n° 19 (`actions/setup-node` 7.2.0, non majeure, fusion automatique si verte) et n° 20 (Node 26, majeure : décision de Claude après lecture des tests) ; relire le ticket « Dependency Dashboard » | demandes fusionnées ou écartées avec raison | Claude | ≈ 20 min | — | — | fait 04/12 : n° 19 et n° 20 fusionnés vers 5 h 25, tests verts (Node 26 : majeure, mais ne sert qu'aux tests) |
| CON-10 | P1 | sécurité | Traiter l'onglet « Security and quality » du dépôt (Romain, 04/12 vers 5 h 16) : alertes Dependabot, analyse de code, analyse des secrets ; via le Chrome de Romain au besoin ; écarter une alerte d'analyse des secrets reste à Romain | chaque alerte corrigée ou écartée avec raison | Claude | ≈ 30 min | — | — | fait 04/12 : alerte n° 2 « closed as fixed » vers 5 h 30 (0 ouverte, 2 closes) ; aucun secret, aucune alerte Dependabot |
| CON-11 | P2 | CI | Optimiser la CI au sens large (Romain, 04/12 vers 5 h 16) : périmètre, profondeur, vitesse, profils de contrôles (ajouter, retirer, modifier), sans retirer un contrôle utile ; mesure avant et après | durée de la CI et contrôles justifiés | Claude | ≈ 1 h | — | — | fait 04/12 (étude Sonnet, 20 exécutions mesurées : Tests 38 s en médiane, CodeQL 69 s hors chemin critique) : annulation des exécutions dépassées, zizmor en ligne (SHA venu d'un fork, action à faille connue), contrôle CHANGELOG ↔ version du code, délais 10 → 5 et 5 → 2 min ; écartés avec raison : cache npm ou pip (≤ 3 s), CodeQL avancé (aucun gain d'attente), voie courte des notes (retirerait le contrôle des codes de compte sur les .md), veille espacée (retarde la détection) ; décision à soumettre : ne pas avancer prod entre 17 h 25 et 18 h 30 |
| CON-12 | P2 | dépôt | Repasser la configuration du dépôt sur ce qu'offre aujourd'hui l'offre GitHub de Romain (Romain, 04/12 vers 5 h 16) : règles de branche, sécurité, Actions, réglages ; via son Chrome au besoin ; tout réglage qui bloquerait la poussée directe sur `main` se soumet à Romain | liste des réglages vus, changés ou laissés, avec raison | Claude ; Romain décide des réglages engageants | ≈ 45 min | — | — | fait 04/12 : dépôt public, déjà au complet (règle sur main avec signatures, détection et blocage des secrets, CodeQL, signalement privé, alertes Dependabot) ; ajouté : suppression des branches après fusion ; écartés : fusion automatique de GitHub (aucun contrôle requis : elle fusionnerait sans attendre les tests), AI Scan et correctifs agentiques (crédits IA payants) |
| CON-13 | P2 | dépôt | Adresses du dépôt après son transfert vers `bowler-hats` (05/12 vers 4 h 40) : `PAGES`, page d'installation, README, `@downloadURL`/`@updateURL`, lien du panneau, tests ; Pages ne redirige pas l'ancienne adresse | favori à jour de nouveau chargeable | Claude | ≈ 30 min | — | — | en cours (05/12 05:48) : v2.50 prête ; fait quand `prod` et Pages servent la v2.50 |
| CON-14 | P1 | dépôt | Réglages après transfert comparés au relevé d'avant transfert du 04/12 (protection-main sans contournement : deletion, non_fast_forward, required_signatures ; environnements attente-veille et github-pages, 1 règle chacun ; Pages depuis `prod` ; CodeQL par défaut, analyse des secrets, push protection, signalement privé actifs) : ruleset `protection-main` et contournements, environnements, Pages depuis `prod`, CodeQL, analyse des secrets, push protection, signalement privé | protections intactes | Claude (lecture), Romain (réglages) | ≈ 20 min | — | CON-13 | en cours (05/12 05:48) : lu par l'API le 05/12 vers 5 h 45, identiques au relevé : ruleset (règles, aucun contournement), CodeQL par défaut, analyse des secrets, push protection, signalement privé, configuration d'org `public-baseline` appliquée, réglages de fusion. Non lisibles par la session (API refusée) : environnements et source de Pages, à relire par Romain ; Pages : un déploiement `github-pages` depuis `prod` après la v2.50 le confirmera |
