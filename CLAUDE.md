# Conseiller Taxe au Giga

Surcouche pour taxe-au-giga.fr qui indique le bonus à acheter (`conseiller.js` ; script utilisateur, favori et page générés par `dev/outils/build.py <version>`) ; veille du jeu dans `dev/veille/`. Dépôt public.

- **Contexte** : `dev/contexte.md` (section « Savoir » en tête). **Registre** (seule liste à faire) : `dev/AVANCEMENT.md`, lignes closes dans `dev/AVANCEMENT-clos.md`. **Cahiers des lots** : `dev/lots/`.
- **Skills** : `passation` (reprise, clôture), `document-versionne`, `interface-outil` (panneau, page).
- **Reprise** : lire ce fichier, la section « Savoir » du contexte, le registre, `git log -10` ; lancer `dev/outils/passation.sh` ; marquer le lot `en cours (JJ/MM HH:MM)` et commiter ce seul fichier.
- **Clôture** : tests verts (`cd dev/tests && npm test` ; veille : `python3 -m unittest dev/veille/test_veille.py`), relecture au barème de `passation`, `CHANGELOG.md`, passe ligne à ligne du registre, `dev/outils/passation.sh --strict`.
- **Jamais** : pousser de 17 h 25 à 18 h 30 ; nommer ici un projet privé, des comptes ou des machines (leurs notes vont dans le dépôt privé du projet) ; un code de compte dans le dépôt.
- Pousser directement sur `main`, sans demande de fusion.
