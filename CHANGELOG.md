# v2.x — Conseil passif et actif, cadence de clic détectée, déposé dans ce dépôt avec ses tests et son simulateur.

## Veille — 04/12/2026 (conseiller inchangé, v2.49)
**Alerte CodeQL `py/redos` n° 2 corrigée** (ouverte depuis le lot V2 du 20/11, `ee8c51f`, dans la lecture des déstructurations). L'expression qui cherche un « = » simple après des blancs et des commentaires `/* … */` pouvait revenir en arrière de façon exponentielle sur « /* » suivi de nombreux « *//* » ; elle écrit maintenant un commentaire sans ambiguïté et lit à sa position au lieu de copier la fin de la page à chaque fermante (une part du « temps de lecture qui croît vite avec le nombre d'accolades » des limites du 20/11, non remesurée). Mêmes verdicts sur 10 cas, entrée piégée lue en moins de 0,1 s (tests de la veille) ; référence inchangée.

## v2.49 — 22/11/2026
**Moins de travail pour le navigateur, horodatages bornés.** Aucun changement du conseil, du plan ni de l'affichage ; le marqueur d'achat (`.tagAdvBest`, `data-adv`), `feedClick(ts)` et `state()` gardent leur contrat.
- **Rafraîchissement 500 ms** (250 ms avant) : les intégrations tierces qui lisent le marqueur d'achat et `state()` comptent sur un délai d'au moins 400 ms ; ne pas descendre en dessous. La position du panneau (`place()`, qui force la mise en page) n'est plus recalculée à chaque tour : à la taille de la fenêtre, au défilement (à 150 ms près), à la taille du panneau (`ResizeObserver`), à chaque écriture dans le panneau, et par un contrôle toutes les 10 tours pour ce que le jeu change de son côté. Chiffres clés réécrits carte par carte : seule la cagnotte change à chaque tour, les deux autres cartes ne sont plus recréées.
- **Sauvegarde des clics toutes les 30 s** (5 s avant), et aussi à la fermeture de la page (`pagehide`) et au passage en arrière-plan (`visibilitychange`, page cachée) : au pire quelques secondes de clics perdues par un plantage, jamais à la fermeture normale.
- **`feedClick(ts)`** : `ts` est ramené dans [maintenant − 24 h, maintenant + 1 s] (un horodatage aberrant faussait le quota ou restait stocké un jour). Les minutes futures (> minute courante + 1), qu'une horloge reculée ou un flux mal daté laissait dans le stockage, sont supprimées au recalcul des minutes passées.
- **`state().drift`** (additif) : liste des écarts entre le jeu et le barème (noms comme dans le bandeau rose), vide si tout correspond.
- **Puissance de clic abrégée** : `#perClick` est lu avec son unité quand le jeu l'abrège (« 2,00 M visites », « 1,20 Md visites »), au lieu de ne garder que les chiffres (« 200 ») et d'afficher un faux écart. Non établi que le jeu abrège : l'affectation de `#perClick` n'est pas dans `dev/veille/reference.json` ; la lecture d'un entier sans unité est inchangée.
- Code mort retiré : la fonction `income`, jamais appelée. Gardés après vérification : la branche « temps infini » du plan et le texte « après quelques clics » (atteignables en Passif, ou sans clic prévu, sans production et sans assez de cagnotte), et la clé `tagAdv-vu` de la v2.14 (pas inerte : un favori figé d'avant la v2.14, encore utilisé, laisse des minutes de moins de 24 h sans cette clé, couvert par un test).
- `SECURITY.md` : le panneau accepte aussi `localhost` et `127.0.0.1` (captures du dépôt) ; la phrase le dit.
- Tests : 12 cas nouveaux (minuteries 500 ms et 30 s ; sauvegarde sur `pagehide` et page cachée, pas avant ; `feedClick` borné ; minute future supprimée ; `drift` ; puissance abrégée, entière et écart réel ; chiffres clés non réécrits sans changement de valeur, en Passif et en Actif). Sabotages vérifiés : réécriture systématique d'une carte, suppression de la sauvegarde sur `pagehide`.

## Documents et veille — 22/11/2026
Références extérieures au projet retirées des fichiers du dépôt. Cahiers des lots V2, V3 et V4 de la veille retirés après report de ce qu'ils portaient de durable dans `dev/contexte.md` (décision du 20/11 et mesures). Textes « à faire » des issues de veille : « conséquences à vérifier : voir la documentation privée du projet, groupe … ». User-Agent de la veille : `veille-page/1.0` (sans adresse). Entrée de référence renommée « routes de classement et de fiche joueur ».
- **Veille plus robuste** : script lancé sous `timeout 300` ; code 124 ou état vide = état « erreur », traité comme une panne (issue sous l'étiquette `veille`, refermée au premier passage conforme). Étape finale `failure() || cancelled()` : ouvre, ou met à jour sans doublon, une issue « Veille : en panne ». Téléchargement borné à 60 s au total (`urlopen(timeout=30)` ne borne que chaque lecture). Tests : User-Agent, durée totale, plafond de taille.

## Veille — 22/11/2026, toutes les nouveautés (conseiller inchangé, v2.48)
**Toutes les diapositives des nouveautés suivies**, avec ou sans mot-clé d'autoclic (proposé le 22/11 en cherchant comment en apprendre plus sur le serveur, lancé par Romain le même jour). Les règles des 8 h ont été annoncées dans une diapositive des nouveautés (build 2026-11-18f) ; jusqu'ici la veille ne gardait que celles qui contiennent un mot-clé (`MOTS`) : une règle annoncée autrement passait inaperçue.
- `autoclic.py` : inventaire `nouveautes` (texte de chaque `.nw-slide` de la page) à côté de `diapositives` (celles à mot-clé, inchangé) ; une diapositive à mot-clé changée fait donc deux écarts, jamais zéro.
- **Bruit attendu** : une issue à chaque diapositive nouvelle ou changée (annonce d'un mode, d'un palier, d'un événement), à lire puis recaler comme les autres. Les diapositives remplies par le script après le chargement (« Hier sur Taxe au Giga ») sont lues telles que la page les livre : un changement de leur gabarit fait un écart, pas leurs chiffres du jour.
- Référence recalée hors réseau sur la page du 22/11 (build 2026-11-20c, relevée à 3 h 38) : seule la section `nouveautes` s'ajoute (4 diapositives), tout le reste est identique ; fichiers à part repris de l'ancienne référence.
- Tests de la veille : 2 cas nouveaux (diapositive sans mot-clé ajoutée, diapositive sans mot-clé changée) ; tout est passé.

## Veille — 21/11/2026, build 2026-11-20c (conseiller inchangé, v2.48)
**Issue #15 traitée** : le build 2026-11-20c ajoute à la page principale un renvoi unique du code postal (`POST /monde/regions.php`, `{code, dep, cp}`, 8 s après le chargement, seulement si le code du compte, un département et un code postal à 5 chiffres sont dans le stockage et que `taxe-giga-cp-ok` manque ; posé à la réponse OK). Commentaire du jeu : le serveur refusait par erreur les codes postaux jusqu'au 20/11/2026 vers 18 h 10 ; la page les renvoie une fois. Le module du globe envoyait déjà le même corps à chaque ouverture et à chaque tampon (`sendDep`, `?v=30`, inchangé).
- Conséquences pour le conseiller : aucune. La requête part de la page et ne touche pas `/api/sync` ; le conseiller ne lit ni n'écrit `taxe-giga-cp`, `taxe-giga-dep` ni `taxe-giga-cp-ok`. Le code postal enregistré est renvoyé une fois au prochain chargement de page, si ce n'est déjà fait.
- Référence recalée au build 2026-11-20c : seul le passage « chargeur et appel du module du globe » change (et l'ordre d'une clé, sans effet) ; barème, 22 règles, détection d'autoclic et fichiers à part (boss, globe, `/regles`, relus au recalage) inchangés. Tests de la veille : tout est passé.

## Veille — 20/11/2026, rythme des images (conseiller inchangé, v2.48)
**Mesure du rythme des images suivie** (20/11/2026). Nouveau passage « mesure du rythme des images (fps, fréquence) » dans la page principale (`principale.py`, groupe `images`) et zone du même nom dans les modules du boss et du globe (`fichiers.py`) : toute instruction dont un nom du code contient `fps`, `frameRate`/`frame_rate`, `frameTime`, `frameCount`, `framesPer…`, `refreshRate` ou `vsync`, au début d'un nom ou en majuscule dans un nom composé (`fpsMax`, `maxFps`, `getFrameRate`, `FRAME_RATE` ; pas `framework`, `keyframes`, `gps`), et toute instruction dont une chaîne est une clé qui en contient un (`o['frameRate']`, `{ "fps": 1 }`) ; les textes (« 60 fps à l'écran ») ne comptent pas. Inventaire vide aujourd'hui (page, `boss-event-net.js`, `boss-site.js`, `monde.js` relevés le 20/11 vers 21 h 20) ; référence complétée de ce seul passage, rien d'autre recalé. « À faire » de l'issue de la page : lire ce que le code en fait et s'il l'envoie ; pour un module, l'issue des fichiers à part nomme la zone, avec son « à faire » habituel.
- Limite : une mesure écrite sans ces mots (écarts entre deux images rangés dans un tableau anonyme) n'est pas vue par ce passage ; ce que la page envoie à `/api/sync` reste suivi (groupe `sync`), et les modules par leur empreinte entière.
- Tests de la veille : 5 cas nouveaux (mots du code relevés, texte ignoré ; page de test vide ; noms composés vus et mots voisins ignorés ; clés entre guillemets ; zone des modules). Relu en contexte neuf (Sonnet, 20/11) : deux sérieux corrigés (noms composés et clés entre guillemets, d'abord manqués), précisions de doc.

## Veille — 20/11/2026, lecteur (conseiller inchangé, v2.48)
**Moins de fausses alertes du lecteur** (lot V4, cahier du lot retiré), pour la détection d'autoclic, le reste de la page et les modules du boss et du globe. Une expression `${…}` de gabarit est maintenant découpée par le lecteur lui-même (`_fin_expr` passe par `lire`) : un `}` dans un commentaire, une chaîne ou une expression régulière ne la coupe plus. Avant, `${ s.replace(/}/g, "") }` ou `${ a /* } */ }` rendaient le code « illisible » et suspendaient le suivi, et `${ f(1) // }` laissait passer sans la voir une déstructuration placée plus loin dans le même `${…}`. Chaque chaîne est comparée sous une forme unique (`forme()`, `contenu()`) : entre apostrophes, guillemets échappés ou non rendus de même. Chaque expression `${…}` est normalisée comme du code. Un reformatage dans un `${…}`, un passage de `'…'` à `"…"` ou `'it\'s'` contre `"it's"` ne font plus d'écart.
- Changé : `\xHH`, `\uHHHH` et `\u{…}` qui donnent un blanc, un caractère de commande ou un substitut isolé restent écrits tels quels ; une paire de substituts est réunie (`'\uD83D\uDE00'` vaut `'😀'`, et ne fait plus planter l'empreinte d'un module). Avant, `'a\x09b'` et `'a b'` se confondaient. Dans un gabarit, tout `$` du texte s'écrit `\$`, pour qu'un texte « ${ » (`\${`, `\x24{`, `$` puis continuation de ligne puis `{`) ne prenne jamais la forme d'une expression. Une continuation de ligne (`\` en fin de ligne, CRLF compris, aussi dans une chaîne `'…'`, qui donnait « illisible ») est retirée : avant, `'a\` puis `b'` (valeur « ab ») se confondait avec `'a\ b'`. Le code compacté garde l'espace entre deux `+` ou deux `-` (`a + ++b` n'est plus `a++ + b`). Le lecteur prend un `/` placé après l'opérateur `/` pour le début d'une expression régulière (`a / /}/.source`). Le texte balayé (chaînes à mot-clé) et les clés des déstructurations se lisent sur la même forme ; le mot-clé se cherche aussi blancs échappés et échappements d'identité rendus en clair (`'sans\xa0pause'`, `'sans\ pause'`, `'auto\click'` restent balayés, aussi dans un `${…}`). Rien de retiré : `decoder()` ne sert plus qu'à un morceau de chaîne coupé, cas qui n'est jamais attendu.
- Limites gardées : dans une chaîne comme dans le code, une suite de blancs est réduite à un espace (`'a  b'` vaut `'a b'`), pour qu'un réindentage de gabarit HTML reste muet ; un objet littéral suivi d'une division (`{a:1} / y`) est lu comme une expression régulière, qui peut avaler la suite sans erreur ; les blancs réduits sont ceux de Python (`\x1c` à `\x1f`, `\x85` bruts compris), et `a`, saut de ligne, `++b` (soit `a; ++b`) a la même forme que `a++`, saut de ligne, `b` (soit `a++; b`).
- Référence recalée au build 2026-11-20b : toutes les sections changent de forme. Elle intègre aussi le globe `?v=30` (palier « PIB mondial », issues #13 et #14), après vérification : même liste de pays que le premier globe.
- Tests de la veille : 71 cas nouveaux (300 en tout). 41 couples de forme unique, égaux ou différents, dont les guillemets échappés, la barre, `\t` et `\x09`, `\${`, `$\{`, `$` d'un gabarit, les continuations de ligne (LF, CR, CRLF, LS, PS), les substituts, `++` et `--`, le contenu d'un `${…}` et un gabarit contre une chaîne ; 5 formes exactes (substituts isolés gardés). 5 déstructurations à `}` dans un commentaire ou une expression régulière d'un `${…}`. 9 chaînes à mot-clé et blanc échappé balayées, chacune avec le texte enregistré attendu. 5 cas sans écart et 6 avec écart dans la page fabriquée. Un code illisible dans ces cas compte comme un échec au lieu d'arrêter la suite. Hors dépôt : 21 sabotages du lecteur et de la forme unique font échouer ces tests ; 25 cas de l'étalon passent sur des copies réelles de la page, des modules et de `/regles` (relevées le 20/11 à 12 h 11), dont les cas des lots V1 à V3 et un module minifié par terser. L'ancien code, sur les trois cas du point 3, donne deux « illisible » et un champ manqué.

## Veille — 20/11/2026, fichiers à part (conseiller inchangé, v2.48)
**Modules du boss et du globe, et page `/regles`, suivis** (lot V3, cahier du lot retiré). Nouveau module `dev/veille/fichiers.py`, section `fichiers` de la référence : dans les modules, des zones de code (contrôles du combat — constantes `CAP`/`CAP3`, `gate()` qui compte et refuse les coups, `hit()`, gardes `isTrusted` —, écouteurs d'événements, globales, classes, clés de stockage, racine de la scène, interface rendue par le montage, gabarit et textes de la scène, contrat de la page ; pour le globe, noms exportés, `launchFree`, `goFree`, stockage, envois, fenêtre, classes, boutons, éléments créés, structure écrite) et une empreinte de chaque fichier entier, sans copie ; dans `/regles`, le texte de cinq sections (`#reprise` exceptée) et la liste des sections. Requêtes de plus selon la décision de Romain du 20/11 : une fois par jour (plage 03:08–03:24 UTC), le module du boss aussi tant que sa version `?v=` diffère de la référence, tous à un envoi sur `main` ou sur demande ; 4 requêtes de plus par jour en temps normal.
- Échecs : un fichier non lu n'ouvre pas d'issue et ne touche pas celles de la page principale ; il est relu aux passages suivants (entrée `rattrapage` du workflow), et signalé au troisième échec de suite, même à côté d'un écart d'un autre fichier ; il attend ensuite la plage du jour suivant. Issues des fichiers à part sous l'étiquette `veille-fichiers`, tenues à part ; un passage qui n'a pas tout lu ne referme ni ne remplace rien. Un module reçu en HTML (vérification anti-robot) compte comme un échec, un fichier illisible comme un écart.
- Options d'essai hors réseau `--fichier-boss-event-net`, `--fichier-boss-site`, `--fichier-monde`, `--fichier-regles` ; `--tous`, `--rattrapage`, `--maintenant`, `--corps-fichiers`. `--maj-reference` lit aussi les fichiers à part et refuse un fichier non lu, une zone ou une section absentes, ou une zone requise vide. README mis à jour. Changé : le téléchargement est commun à la page et aux fichiers (`telecharger()`, même plafond `MAX_PAGE`) ; le test « une seule requête par passage » se joue à une heure fixe hors de la plage. Rien de retiré.
- Référence recalée avec la section `fichiers` (modules relevés le 20/11/2026 : boss `?v=1794501311`, globe `?v=29`) ; sections de la page principale inchangées.
- Tests de la veille : modèles fabriqués des deux modules et de `/regles` (aucune copie des fichiers du jeu), 84 cas nouveaux (229 en tout) : un écart nommé par zone et par section, empreinte seule, fonction disparue ou réécrite en flèche, second `hit` local hors zone, section imbriquée, reformatage et `#reprise` sans écart, texte piégé inerte (rapport et message d'échec), recalages refusés (zone ou section absente, zone requise vide, fichier non lu), plan du passage (plage et ses bornes, version, rattrapage, plafond d'essais, demande, globe coupé), requêtes comptées et adresses, hors réseau sans requête, échecs passager et qui dure (seul ou à côté d'un écart), page principale inaccessible, écart principal avec module injoignable, étiquettes distinctes pour deux écarts d'un même fichier. Hors dépôt : 39 sabotages des défenses nouvelles font échouer ces tests, dont 4 du workflow sur une simulation de ses étapes d'issues (faux `gh`, 11 scénarios) ; 28 cas de l'étalon sur des copies réelles des fichiers conformes à l'attendu, dont un module minifié (écart).

## Veille — 20/11/2026 (conseiller inchangé, v2.48)
**Reste de la page principale suivi, sans requête de plus** (lot V2, cahier du lot retiré). Nouveau module `dev/veille/principale.py`, section `page` de la référence, 16 passages lus dans la page déjà téléchargée : `cadence()` et `taxHit()`, l'origine des horodatages de `clickTimes` ; les deux émissions vers `/api/sync`, chacune ancrée dans sa fonction (`flush` jusqu'à son envoi, `beacon` en entier), `cardFlags()` et tout autre envoi à `/api/sync` ; la règle des pseudos (`taxerName`, `NOUNS`, `ADJS`) ; le chargeur du boss, sa version `?v=`, le bandeau du Dépité, le contrat `window.TaxeBoss` (affectation et ajouts) ; les routes de classement et de fiche joueur (`/api/leaderboard`, `/api/taxer`) ; le chargeur et l'appel du module du globe, et sa version. Ancre disparue = écart « introuvable » ; un inventaire garde ses doublons (un second site d'appel identique est vu ; de même pour les instructions de la détection d'autoclic) ; une instruction prise dans un objet littéral l'est avec son énoncé entier ; version d'un module montrée en clair (`29` → `30`, et lue comme une date quand elle en a la forme). Issue au sujet « page » (titre propre), « mixte » dès que deux plans changent.
- Détection d'autoclic, restes de la relecture du 19/11 : la clé `AC_KEY`, les minuteries des fonctions `ac…` et de `durWarn`, les envois à `/api/feedback`, les fenêtres créées par le script (`setAttribute('role', 'dialog')`, `createElement('dialog')` ; la bulle « Bug ou idée ? » entre dans l'inventaire, bruit assumé), les champs lus par crochets (`d['acX']`) ou par déstructuration (tout motif `{ … } =` du code, gabarits compris), lue sur le découpage du lecteur (accolades appariées dans le code seul, commentaires et chaînes délimités) et non sur le texte brut ; un reste `...acX` n'est plus pris pour un champ lu. Retiré de la liste des limites : ces cinq points ; restent la clé calculée, la déstructuration sans `=` (paramètre sans valeur par défaut, boucle), et la minuterie qui passe par une fonction intermédiaire.
- Limites écrites (choix de Romain du 20/11, après le second arrêt des corrections de la lecture des déstructurations) : `${…}` contenant un `}` dans un commentaire ou une expression régulière mal découpé (« illisible » le plus souvent, un cas de faux « conforme »), repris au lot V4 ; temps de lecture qui croît vite avec le nombre d'accolades ; objet en valeur par défaut d'une déstructuration pris pour un champ (bruit).
- Référence recalée au build 2026-11-19d (barème et 22 règles inchangés ; sections autoclic et page). `--maj-reference` refuse aussi une ancre ou un inventaire attendu absents du reste de la page.
- Tests de la veille : modèle du reste de la page dans la page fabriquée, 88 cas nouveaux (145 en tout ; un par point, les deux corps de `/api/sync` séparément, l'origine des horodatages, chargeur, bandeau et ancre disparue, version du globe), reformatage, commentaire et chaîne qui citent les noms suivis sans écart, une seule requête par passage (téléchargement compté), aucun code de compte dans le dépôt (les pseudos « Gobe-Octet » permis), 28 déstructurations relevées par les relectures, chacune avec son instruction attendue (commentaires, chaînes à `//` ou `/*`, accolade dans un commentaire, échappements, déclarations multiples, affectation, gabarit, nom local, reste, boucle). 56 sabotages des défenses nouvelles font échouer ces tests. Essayé sur une copie de la vraie page, hors dépôt : 34 modifications qui font un écart nommé, 3 qui n'en font pas (build seul, reformatage, commentaire), page actuelle conforme.

## Veille — 19/11/2026 (conseiller inchangé, v2.48)
**Détection d'autoclic du jeu suivie** : la veille n'avait rien signalé au build 2026-11-18f, qui a ajouté les règles « 175 000 clics en 8 h », « 8 h sans pause » et « 22 h sur 24 » ; ses 22 passages, choisis à l'avance, ne voyaient pas ce qui arrivait ailleurs dans la page. Nouveau module `dev/veille/autoclic.py`, trois filets comparés à la référence : **zones de code** (corps entiers, signature comprise, de `durWarn`, `acNotice`, `acShow`, `acPick`, `acWarnShow`, `acWarnClose`, `oneShot`, et toute instruction qui lit un champ `ac…`/`autoclick`, la garde `isTrusted` ou appelle `oneShot`, chaîne `if … else` comprise, gabarits `${…}` compris) ; **inventaires** (champs de détection lus, id des fenêtres du HTML et de celles que le script écrit dans une chaîne, texte de `acOv`, `durOv`, `acWarnOv` et des diapositives des nouveautés qui parlent d'autoclic) ; **balayage** de toute chaîne du code et de tout texte de la page à mot-clé (autoclic, trich…, « sans pause », « sous surveillance »…), y compris les textes qu'une règle suit déjà. Limites écrites dans `dev/contexte.md` (champ qui ne s'appelle pas `ac…`, texte neuf sans mot-clé…). Comparaison après normalisation (commentaires retirés, blancs réduits, échappements décodés) : un reformatage ne déclenche rien. Petit lecteur JS (chaînes, gabarits, commentaires, expressions régulières) ; zone introuvable ou code illisible = écart, jamais un « conforme ». Référence recalée au build 2026-11-18f (règles d'avant inchangées).
- Issues : titre selon la nature de l'écart (détection d'autoclic, barème, ou les deux) et « à faire » propre à l'autoclic ; build au constat écrit en clair ; empreinte calculée sur les textes entiers, indépendante du build ; corps plafonné à 60 000 caractères (rapport complet dans le résumé de l'exécution) ; élément modifié montré par sa différence morceau par morceau, chaque morceau coupé autour de ce qui change ; un écart remplace les autres issues de veille encore ouvertes (refermées avec un renvoi) ; listes d'issues lues jusqu'à 100 (30 avant) ; code illisible pour la veille : titre propre (« le code du jeu n'a plus la forme connue »).
- Changé : une page du jeu reçue dont le code n'a plus la forme connue (`const SHOP = [` ou `const BUILD` absents, ex. code minifié) donne une « erreur d'analyse » au lieu d'une « page inaccessible » (qui sautait un passage sur deux) ; un numéro de build piégé aussi. `--maj-reference` refuse d'écrire une référence où une règle, une zone ou une fenêtre manque (avant : enregistrée vide, puis jamais signalée). Options `--reference` et `--corps`.
- Découpage des blocs `<script>` : une balise de fin à blancs ou à attributs (`</script\t\n bar>`, `</SCRIPT x>`) est reconnue comme par un navigateur ; avant, deux blocs auraient été lus comme un seul, et la veille aurait conclu « illisible » à tort (alerte CodeQL `py/bad-tag-filter` n° 1, 19/11 ; découpage pour lire, pas filtre de sécurité).
- Tests de la veille : page fabriquée avec un modèle de la détection d'autoclic et les pièges du lecteur ; 30 modifications qui doivent faire un écart ; reformatage, commentaire, échappement et build seul sans écart ; référence sans section autoclic ; empreinte, sujets, texte piégé, recalage refusé, code méconnaissable, plafond, contenu de `reference.json`. 19 sabotages du code (lecteur, normalisation, rendu inerte, plafond, empreinte, recalage, différences, fenêtres, mots-clés) font échouer ces tests ; sans test dans le dépôt : l'import protégé et le seuil d'appariement des différences. Essayé aussi sur une copie de la vraie page, hors dépôt : 22 modifications qui font un écart, 3 qui n'en font pas (reformatage, build seul, paragraphe sans rapport), et une copie minifiée par esbuild (« erreur d'analyse »).

## v2.48 — 15/11/2026
Grands nombres harmonisés avec les outils de suivi associés et le jeu : le billion (10¹²) s'écrit « Bn » au lieu de « T » (un trillion vaut 10¹⁸ en français). Unités du jeu (M, Md, billion) ; le billion dès 10¹², alors que le jeu garde « Md » jusqu'à 10¹⁵ (lisibilité, choix de Romain). Tests des seuils Md et Bn.

## v2.47 — 10/11/2026
`state().adv.plan[]` porte le **gain de chaque achat** : `gainProd` (visites/s de production en plus) et `gainClic` (visites par clic en plus ; × la cadence retenue `adv.cps` = gain/s des clics), hors bonus en cours. Pour l'infobulle des prochains achats d'un outil de suivi. Choix des achats inchangé.

## v2.46 — 10/11/2026
**Absences écartées en entier** (relecture du 10/11, validée par Romain). Le mode Auto compte comme présence (à 0 clic) les minutes d'une pause de moins d'1 h — c'est la règle de la v2.24, pensée pour un jeu passif à la main entrecoupé de séries. Mais il comptait aussi les 60 premières minutes de **toute** pause, même celle qui devient une absence : pour un compte qui clique en continu avec une pause la nuit, cadence fantôme de ~3,9 clics/s toute la nuit, puis moyenne trop basse d'un tiers jusqu'à 2 h après le réveil. Désormais les minutes d'une pause ne comptent que si elle finit en moins d'1 h (la pause en cours compte tant qu'elle n'a pas dépassé 1 h) ; au-delà d'1 h sans clic, le compte est **absent** : aucun clic prévu en Auto (« Clics +0/s · absent · moyenne x/s »), la moyenne d'avant reste affichée et reprend au retour. Pauses de moins d'1 h : inchangées. Effet sur le revenu ~0 (−0,1 % estimé avant) ; affichage et heures du plan justes la nuit et au réveil. 2 tests jsdom (nuit, pause de 40 min).

## v2.45 — 10/11/2026
**Plafond horaire : cadence tenable comptée** (constat sur un compte qui clique en continu, au plafond 24 h/24). La cadence retenue était bornée par le **reste** du quota horaire réparti sur 15 min (`left / 900`) : un compte qui clique en continu au plafond n'a presque jamais de reste, d'où une cadence retenue ~0 et des clics estimés à quelques M/s (ou « non comptés ») alors que le jeu en créditait ~37 M/s — la fenêtre de 24 000 clics est **glissante** et se libère au rythme où l'on cliquait il y a une heure. Désormais la place disponible sur les 15 prochaines minutes = reste du quota **+ clics des minutes qui sortent de l'heure glissante pendant ce temps** (`cadence().sort`). Effets : revenu des clics et plan d'achats justes au plafond (les bonus de clic n'y sont plus sous-évalués) ; « Clics non comptés » seulement quand rien ne se libère ; alerte « au plafond de 24000 clics/h : X/s possibles » ; l'alerte « bientôt 24000 clics » ne s'affiche plus quand la cadence n'en est pas limitée. Sous le plafond (compte indétecté) : inchangé. 2 tests jsdom ajoutés.

## v2.44 — 09/11/2026
**Bonus d'après-combat du Dépité pris en compte** (build du jeu 2026-11-09a). Le jeu affiche dans `#perClick` la puissance de clic **×bonus du Dépité** (`power() = floor(clickPower() × bossMult())`, clics ×1,5 à ×2,5 après une victoire de boss) ; le conseiller la comparait à sa puissance sans bonus → bandeau rose « Le jeu ne correspond plus au barème connu (puissance de clic) » pendant tout le bonus, alors que le jeu n'avait pas changé. Désormais : indicateur ⚔️ lu (multiplicateur et fin, retenue sous une Frénésie ou une Rafale qui le masquent), contrôle fait contre la puissance ×bonus, clics ×bonus dans le revenu et le plan d'achats (cumulé avec la Rafale ×10, comme le jeu), alerte « ⚔️ Dépité : clics ×… · encore … » et mention dans la colonne Clics. Corrige aussi l'oubli de l'événement en cours quand l'indicateur montrait le Dépité. Le « rendement » soutenu reste hors bonus. Bonus commencé sous une Frénésie ou une Rafale : multiplicateur déduit de la puissance affichée. Limite connue : un événement qui commence pendant le Dépité n'est lu qu'à la fin de celui-ci (l'indicateur du jeu le masque). Veille : 22 passages suivis (+ puissance affichée, + indicateur du Dépité). 5 tests jsdom ajoutés.

## v2.43 — 09/11/2026
`window.__tagAdv.state()` enrichi de `me` (= `me.id` lu en `localStorage['taxe-giga-me']`, forme `{id}` posée par le jeu — sert le pseudo public et les rangs via l'API) et `badges` (ids gagnés, lus en `localStorage['taxe-giga-badges']`, forme objet `{id:1}` vérifiée dans la source du jeu). Pour des outils de suivi de progression hors dépôt. Lecture seule, jamais affiché ni écrit, repli propre (`null`/`[]`) sur stockage absent ou corrompu. Additif comme `adv` en v2.39 : conseil, affichage et performance inchangés. Test jsdom ajouté (cas nominal + repli).

## v2.42 — 08/11/2026
Ligne du plan (détails) sur une seule ligne, qui ne saute plus : « **plan : 110.50 M/s = production + clics 4.4/s** » (avant : « plan calculé sur … : production + clics à … », 314 px pour 310 disponibles, passant de une à deux lignes selon la largeur des chiffres). Chiffres de largeur fixe dans les détails ; la ligne du plan est coupée par des points de suspension plutôt que renvoyée à la ligne si une valeur extrême débordait (mesuré dans Chrome : 264 px au plus, avec « Md » et 0.52 clic/s).

## v2.41 — 08/11/2026
Alerte de cadence reformulée pour être plus claire. Avant : « cadence ramenée à X : reste Y clics sur le quota de l'heure ». Après : « **Réduire la cadence à X/s : il reste Y clics avant le plafond horaire** » (et pour le plafond/minute : « Réduire la cadence à X/s : plafond de 1030 clics par minute »). Même mécanisme, formulation actionnable. La limite reste à 24 000.

## v2.40 — 07/11/2026
Étapes d'un jour suivant distinguées dans la liste : badge « +1 », « +2 » devant l'heure, affichée sans les minutes (fausse précision à plus d'un jour). Plus de passage trompeur 17:18 → 11:20 sans repère de jour. Colonne de l'heure ajustée au contenu, titre tronqué d'un cran quand un badge apparaît.

## v2.39 — 07/11/2026
`window.__tagAdv.state()` enrichi d'un objet `adv` (production, clics retenus et en direct, rendement total, cadence retenue et moyenne mesurée, prochains achats du plan), pour le suivi du Conseiller par un outil externe. Additif : le conseil, l'affichage et la performance sont inchangés, comme les champs existants (`wallet`, `own`, `boost`, `cadence`, `minis`).

## v2.38 — 07/11/2026
Flux de clics externe `window.__tagAdv.feedClick(ts)` : une automatisation ou une intégration tierce peut signaler un clic « taxer », compté comme un vrai clic pour la cadence (mode Auto). Additif et O(1) — les vrais clics restent comptés par le listener DOM, aucun autre comportement ni la performance n'est modifié.

## v2.37 — 06/11/2026
Ligne « Prochain achat » sur une seule ligne : « Prochain achat à 21:57 (43 min 40 s) », plus courte (elle passait de une à deux lignes selon les chiffres du compte à rebours), chiffres de largeur fixe.

## v2.36 — 05/11/2026
Production en bleu, clic en rose, sans légende : boutons Passif et Actif, étiquettes Production et Clics du bas, barre à gauche du conseil et de chaque achat de la liste (utile en Auto, qui mêle les deux).

## v2.35 — 05/11/2026
En-tête du panneau sans l'icône du boulier, illisible à cette taille. Réglage du son sur une ligne.

## v2.34 — 05/11/2026
Son de la Facture dorée rappelé toutes les 3 s tant qu'elle est à l'écran (deux notes plus graves que le premier son ; 4 rappels au plus sur ses 15 s), jusqu'à ce qu'elle soit cliquée ou disparaisse.

## v2.33 — 05/11/2026
Signal sonore, à cocher dans les détails (désactivé par défaut, retenu) : quatre notes à l'apparition d'une Facture dorée, trois au début d'un événement du jeu ; rien au chargement du panneau pendant un événement déjà en cours. Sons produits par le navigateur, sans fichier ; un son d'essai à l'activation. Le jeu ne montre la facture que si son onglet est visible à l'écran : le son prévient quand on regarde une autre fenêtre, pas quand l'onglet est caché.

## v2.32 — 05/11/2026
Alertes plus courtes, sur une ligne : « 📣 Jour de mobilisation ×2 · encore 7 h 44 », « 🔥 Frénésie ×3 · encore 40 s » (la colonne Production indique déjà ce qui est multiplié).

## v2.31 — 05/11/2026
Audit (relecture indépendante des v2.12 à v2.30). Corrigé :
- Sécurité : nom d'événement lu sur la page du jeu échappé avant d'entrer dans le panneau (il pouvait y injecter du HTML, gardé dans le navigateur jusqu'à la fin annoncée) ; mémoire d'événement et compteur de clics validés au chargement ; veille : numéro de build du jeu validé avant d'entrer dans une issue.
- Événements du jeu : la suite des achats comptait le ×mult seulement pour le premier ; le remboursement d'un achat compte désormais les bonus en cours sur leur durée ; événement oublié dès que l'indicateur du jeu ne le montre plus (annulé, écourté, fini), mémoire écrite seulement quand elle change.
- Robustesse : une erreur s'affiche dans le panneau au lieu de le figer, et un second clic sur le favori l'arrête toujours ; état propre (plus de marque ni de fond vert) quand la boutique est illisible ; horloge qui recule ; cagnotte estimée sans la sauvegarde du jeu antérieure à un achat ; cadence prévue de 0 ramenée au minimum (0.1) au lieu de 5 ; enveloppe du mode mini inactive une fois le panneau arrêté.
- Moyenne de présence : les minutes sans clic en début de fenêtre comptent comme dans la simulation qui a fixé le seuil ; libellé exact.
- Performance : compteur de clics (19 Ko sur 24 h) écrit seulement s'il a changé, au lieu de toutes les 5 s ; placement calculé après les écritures du rafraîchissement.
- Veille : un plantage de l'analyse donne une issue « erreur d'analyse », plus une fausse « page inaccessible » ; nombres du tableau du jeu au format 1e+6 lus. Construction : version obligatoire et validée ; script utilisateur limité au cadre principal (@noframes).
- Tests : 7 nouveaux cas du panneau (suite des achats pendant un événement, nom piégé, événement fini, stockage corrompu, bornes de la cadence) ; tests de la veille sur des pages fabriquées ; l'intégration continue vérifie que les fichiers générés sont à jour.

## v2.30 — 05/11/2026
Colonne « En direct » : cadence sur les 5 dernières secondes (fenêtre glissante) au lieu de la moyenne depuis le début de la série : un changement de rythme se voit en quelques secondes, une pause fait baisser le chiffre aussitôt. Sans effet sur le conseil.

## v2.29 — 05/11/2026
Détails : ouverts d'office en Actif seulement tant qu'aucun choix n'a été fait ; ensuite, le choix (ouverts ou fermés) est retenu, y compris en repassant en Actif. Bouton des détails : chevron dessiné, à la taille de son carré, qui se retourne à l'ouverture.

## v2.28 — 05/11/2026
Placement du panneau plus robuste : le bouton TAXER flottant compte aussi comme obstacle, une quatrième place (en haut à gauche) est essayée, et si aucune n'est libre, le panneau prend celle qui recouvre le moins au lieu de revenir en bas à droite.

## v2.27 — 05/11/2026
Colonne « En direct » : la série de clics s'arrête après 5 s sans clic (8 s avant) ; sans effet sur le conseil, calculé sur la moyenne. Cadence prévue du mode Actif réglée en tête des détails, dépliés au passage en Actif, au lieu d'une ligne sous l'en-tête.

## v2.26 — 05/11/2026
Pendant une série de clics, la colonne des clics passe « En direct » (ce que la série rapporte, Rafale comprise) au lieu d'une ligne en plus : le panneau ne change plus de taille en cliquant. Rafale signalée par le seul bandeau jaune du haut (elle l'était aussi en bas). Détails ouverts par une flèche au bout des chiffres clés, au lieu d'une ligne entière. Veille : un seul essai par passage ; après une page inaccessible, la relance suivante est sautée sans requête au site, et l'issue n'est ouverte qu'au deuxième échec de suite.

## v2.25 — 05/11/2026
Événements du jeu (build 2026-11-04n, premier le 05/11 de 12 h à 20 h : « Jour de mobilisation », production ×2) : lus sur l'indicateur du jeu, comptés dans la production, le plan et les délais pour leur durée, cumulés avec la Frénésie (×4 au lieu de ×3) ; signalés en alerte. Veille : l'indicateur des bonus est suivi (17 règles).

## v2.24 — 05/11/2026
Mode Auto : moyenne sur les 3 dernières heures de présence, cherchées sur 24 h. Au-delà d'1 h sans clic, c'est une absence, écartée : au retour d'une nuit onglet ouvert, le conseil repart sur la cadence d'avant au lieu de partir de zéro pendant 3 h. Seuil choisi par simulation (dev/sim/presence.py) : le plus robuste parmi 30, 45, 60, 90 min et un seuil adaptatif.

## v2.23 — 05/11/2026
En direct : pendant une série de clics (Auto, Actif), une ligne donne sa cadence et ce qu'elle rapporte (Rafale comprise) ; elle disparaît 8 s après le dernier clic. Décompte des clics sur l'heure et la minute retiré du détail : les limites restent signalées en alerte quand elles approchent.

## v2.22 — 04/11/2026
Limites de clics du serveur relevées par le jeu (build 2026-11-04l) : 1030 par minute (17.2/s) et 24000 par heure, au lieu de 760 et 18000 ; détection d'autoclic inchangée (10 min au plafond). Barème et puissance de clic inchangés.

## v2.21 — 04/11/2026
Sélecteur de mode centré dans l'en-tête : 15 px d'écart avec le numéro de version comme avec – et ✕ (6 px avant).

## v2.20 — 04/11/2026
Sélecteur de mode dans l'en-tête, sur une seule ligne avec le titre et la version ; Facture dorée et Rafale signalées par un bandeau jaune sous l'en-tête. Cadence prévue du mode Actif : champ élargi, au point décimal (la virgule reste acceptée à la saisie), flèches haut et bas par pas de 0.5.

## v2.19 — 04/11/2026
Suite des achats : plus de numéros ; prix à trois chiffres (le conseil du haut garde le prix exact) ; l'heure partout, en pastille verte quand l'achat est possible aussitôt après le précédent. Les noms ont la place de tenir presque tous en entier. Modes Auto, Passif et Actif réunis en un sélecteur compact, sur une ligne séparée du conseil par un filet.

## v2.18 — 04/11/2026
Suite des achats en colonnes alignées, une ligne par achat : nom (coupé par « … » s'il est trop long), nombre possédé après achat, prix, heure (« aussitôt » au lieu de « tout de suite »). Conseil en attente : « devient ×n » ajouté, « ne rien acheter d'autre d'ici là » sur sa propre ligne.

## v2.17 — 04/11/2026
Bas du panneau : le « revenu » mêlait production réelle et clics supposés. Il est remplacé par la production automatique (réelle, ×3 pendant une Frénésie), l'apport des clics à la cadence retenue (moyenne en Auto, prévue en Actif, ×10 pendant une Rafale) et la cagnotte, sur trois colonnes fixes qui ne se déforment plus ; le revenu supposé par le plan est nommé dans « détails ». Favori figé compressé par terser : 22428 caractères au lieu de 31969 ; plafond des tests porté à 60000, sous la limite de Firefox (65536 caractères ; Chrome : 2 Mo).

## v2.16 — 04/11/2026
Bas du panneau lisible : revenu, cagnotte et cadence retenue en chiffres clés ; alertes (Frénésie, Rafale, limites de clics) sur fond coloré, affichées seulement quand elles comptent ; moyenne, série en cours et décompte des clics repliés sous « détails » (état retenu).

## v2.15 — 04/11/2026
Mode Auto : moyenne comptée sur les seules minutes notées depuis cette version. Les versions antérieures ne gardaient que les minutes avec clics : prises pour du jeu observé, elles gonflaient la moyenne (2.2 clic/s affiché pour environ 1 clic/s réel). Ces minutes restent dans le quota horaire ; l'alerte des 18000 clics par heure s'affiche aussi quand la moyenne est nulle. Veille : 6 passages par heure au plus (délai de 15 min, plus les passages lancés par un envoi).

## v2.14 — 04/11/2026
Mode Auto : cadence moyenne des clics sur le temps de jeu observé des 3 dernières heures (30 min comptées au moins), au lieu de celle de la série en cours ; des séries espacées (passif la plupart du temps, quelques séries par heure) donnent un conseil stable, sans pousser des bonus de clic pendant une série (simulation sur une partie réelle : jusqu'à 21 % de visites en moins sur 24 h avec l'ancien conseil). Clics du mode mini du jeu (build 2026-11-04e) comptés. Rafale de la Facture dorée : en-tête jaune « cliquer ! ». Panneau placé hors du grand bouton TAXER, qu'il couvrait à 1280 et 1440 px de large et sur téléphone. Veille : page demandée compressée (102 Ko au lieu de 327 Ko), relance réessayée sur une erreur passagère de GitHub. Page d'installation alignée sur ces changements.

## v2.13 — 03/11/2026
Grands nombres : le jeu (build 2026-11-03m) affiche cagnotte et prix en « billions » au-delà de 1e15 ; le panneau les lit, au lieu d'annoncer une boutique introuvable. La veille suit ce format (16 règles).

## v2.12 — 03/11/2026
Polices du jeu (Space Grotesk, IBM Plex Mono) : le panneau reprend celles que la page du jeu charge déjà, la page d'installation les sert elle-même (polices/, licence SIL OFL 1.1) au lieu de Google Fonts, qui recevait l'adresse IP des visiteurs. Page d'installation déclarée en UTF-8 avec une fenêtre d'affichage mobile : elle s'affichait jusqu'ici à la largeur d'un ordinateur sur téléphone.

## v2.11 — 03/11/2026
Audit : panneau 3 à 19 fois moins coûteux par rafraîchissement (Chrome : 0.9–3.5 ms → 0.1–0.4 ms ; formateur d'heure unique, plan calculé une fois par étape, DOM réécrit seulement si changé), glissement arrêté sur pointercancel, constantes uniques. Sécurité : panneau et favori limités à taxe-au-giga.fr ; veille durcie (page plafonnée à 3 Mo, regex bornées, texte du jeu neutralisé dans les issues et hors des journaux, relance plafonnée, actions épinglées par empreinte, Node 22).

## v2.10 — 03/11/2026
Numéro de version du panneau cliquable : il ouvre le dépôt GitHub dans un nouvel onglet, pour signaler un écart ou suivre les versions. Un appui sur le lien ne déplace pas le panneau.

## v2.9 — 03/11/2026
Jeu en build 2026-11-03h : Décret d'application porté de +25000 à +100000 visites par clic, et autoclic repéré après 10 min au plafond de 760 clics/min (3 min avant). Écart trouvé par la veille lancée à la main, ses passages programmés n'ayant pas démarré.

## v2.8 — 03/11/2026
Compte à rebours à la seconde (« 3 min 05 s ») au lieu de la minute arrondie, panneau rafraîchi 4 fois par seconde. Cagnotte affinée par la sauvegarde exacte du jeu plus la production et les clics TAXER faits depuis : l'affichage arrondi à 10 M près en milliards décalait l'attente de plusieurs minutes et ignorait les clics entre deux rafraîchissements.

## v2.7 — 03/11/2026
Numéro de version affiché dans l'en-tête du panneau, pour savoir quelle version le favori a chargée ; il est écrit dans la source par build.py, seule déclaration du numéro.

## v2.6 — 03/11/2026
Favori à jour en bouton principal : il charge conseiller.js depuis GitHub Pages à chaque clic (paramètre à la minute contre le cache de 10 min) et signale un échec de chargement. L'ancien favori reste proposé en version figée (bookmarklet.txt).

## v2.5 — 03/11/2026
Panneau passé sous la Facture dorée (z-index 60, elle est à 70 : il pouvait la recouvrir) et en-tête jaune quand elle est à l'écran. Frénésie et Rafale affichées avec le revenu réel du moment, Rafale (clics ×10) comptée dans les délais ; le compteur « Production /s » du jeu, lui, ignore la Frénésie.

## v2.4 — 03/11/2026
Cadence moyennée sur la dernière minute de la série en cours et arrêt fixé à 8 s sans clic : la v2.3 (15 s, arrêt dès 2 s) faisait chuter la cadence à chaque courte pause. Règles du jeu revérifiées à 14 h 25 : page identique (build 2026-11-03e), production et puissance de clic du serveur égales au modèle.

## v2.3 — 03/11/2026
Arrêt des clics détecté en 2 à 5 s (4 intervalles habituels) au lieu de jusqu'à 2 min ; cadence mesurée sur la série en cours (15 s). Une pause d'1 s pour acheter ne fait pas basculer le conseil.

## v2.2 — 03/11/2026
Captures d'écran dans le README (passif, Auto en cliquant, téléphone) et bouton vers la page d'installation : GitHub retire les liens javascript: des README. Panneau réduit à l'ouverture sous 600 px de large.

## v2.1 — 03/11/2026
Mode Auto par défaut : cadence mesurée sur les clics TAXER (2 min), limitée à 760/min et au reste du quota de 18000/h réparti sur 15 min ; compteur horaire gardé au rechargement. Plafond fixe de 5/s retiré : il sous-estimait le clic sous 12.7/s. Nombres au point décimal, formulations impersonnelles.

## v2.0 — 03/11/2026
Mode Actif (clics à cadence réglable, plafonnée à 5/s par la limite serveur de 18000 clics/h), Frénésie comptée, bouton du jeu seul juge de « achetable ». Panneau placé au-dessus du bouton TAXER flottant ; contrôle de la puissance de clic affichée.

# v1.x — Conseil passif seul.

## v1.0 — 03/11/2026
Premier conseiller (hors dépôt) : surligne le bonus passif qui minimise attente + remboursement, d'après le barème lu dans le code du jeu (build 2026-11-03e).
