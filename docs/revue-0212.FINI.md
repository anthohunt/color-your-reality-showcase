# Revue du 02/12/2026 : color-your-reality-showcase (FINI)

- Branche : https://github.com/anthohunt/color-your-reality-showcase/tree/revue-0212 (rien n'est fusionné dans `main`).
- CI verte (vérifications du contenu et liens externes) : https://github.com/anthohunt/color-your-reality-showcase/actions/runs/46906928199
- Audit complet : [docs/audit-0212.md](audit-0212.md) (33 critiques).

## Commits sur `revue-0212`

1. `Diagrams: fit label pills, drop empty pills, add descriptions` : les deux SVG.
2. `Add the 02/12 review audit` : le fichier d'audit.
3. `README: state the showcase scope up front, add limits, credits and license` : README.md et README.fr.md.
4. `Add content checks and a GitHub Actions workflow` : `tests/test_showcase.py` (12 tests, bibliothèque standard uniquement) et `.github/workflows/checks.yml`.
5. `Audit: do not repeat e-mail addresses` : l'audit citait deux adresses, elles sont masquées.

## Suivi des critiques

| # | Niv. | Critique | Suite |
|---|---|---|---|
| C1 | Haute | Aucune image au casque, seulement le simulateur | **non fait** : il faut filmer au casque, ce que je ne peux pas faire. La section *Limits* le dit maintenant. |
| C2 | Haute | Aucun chiffre de performance | **non fait** : aucun chiffre n'est prouvé dans le dépôt, donc je n'en invente pas. *Limits* le dit. À fournir : latence YOLO et fps mesurés au casque, avec la date et la méthode. |
| C3 | Haute | Contexte et rôle d'Anthony flous | **à valider par Anthony** : l'encadré du haut dit maintenant « Built by Anthony Hunt at the school ». Reste à trancher : nommer l'école (le site le fait déjà), et ajouter la durée, l'équipe et le commanditaire. |
| C4 | Haute | `.claude/settings.json` publié (bypassPermissions, identité Git) | **à valider par Anthony** : le fichier est gardé, car il pilote les sessions de revue. Avant toute fusion, faire `git rm .claude/settings.json` et ajouter `.claude/` au `.gitignore`, puis supprimer les branches `revue-0212` et `claude/revue-color-reality-0qf912`. |
| C5 | Moyenne | Le README français affiche d'abord la démo et le schéma anglais | **fait** (et vérifié par un test) |
| C6 | Moyenne | Boucle courte en 800 px, vidéo complète retirée | **non fait** : il faut un nouvel export, au moins 1280 px de large, et décider où héberger la vidéo complète (par exemple /clips/ sur ingevision.cloud). |
| C7 | Moyenne | Topics trop pauvres | **à valider par Anthony** : liste proposée plus bas |
| C8 | Moyenne | Aucune licence | **fait, à valider par Anthony** : section *License* « aucune licence, © Anthony Hunt, le code appartient à l'école ». Confirmer que les images appartiennent bien à Anthony et non à l'école. |
| C9 | Moyenne | Matériel et OS cibles absents | **non fait** : rien dans le dépôt ne le prouve. L'API caméra passthrough implique un Quest 3 ou 3S ; à confirmer, puis ajouter une ligne *Hardware*. |
| C10 | Moyenne | YOLO, Ultralytics (AGPL-3.0) et QuestRoomScan ni liés ni crédités | **fait** : tableau *Built with*, licences comprises |
| C11 | Moyenne | Jargon (Wagon, HMS, QuestRoomScan, editor tests) | **fait** : « Wagon » retiré du texte et du schéma, HMS écrit en entier et expliqué, rôle de QuestRoomScan, « EditMode » précisé |
| C12 | Moyenne | Rôle actuel du scan de la pièce flou | **fait, à valider par Anthony** : j'ai ajouté une phrase tirée du schéma (le scan fournit le volume 3D d'ancrage). Confirmer que c'est exact pour la 1.5.x. |
| C13 | Moyenne | « 90 of 91 » invérifiable, échec non expliqué | **à valider par Anthony** : *Limits* mentionne le test en échec ; il manque son nom et sa cause. |
| C14 | Moyenne | « October 2026 » déjà daté | **non fait** : seul Anthony sait si l'état a changé. Mettre à jour la date et les versions. |
| C15 | Moyenne | Pas de CI | **fait** : run vert ci-dessus |
| C16 | Moyenne | Branches mortes (`refonte`, `claude/...`, `revue-0212`) | **à valider par Anthony** : gestes plus bas. Je ne supprime pas de branche distante. |
| C17 | Moyenne | Pas de *Limits*, explication « code privé » reléguée en bas | **fait** |
| C18 | Moyenne | Fiche en ligne : slogan différent, og:image d'un autre projet | **à valider par Anthony** : geste de production plus bas |
| C19 | Moyenne | Blocs manquants face aux dépôts de référence | **fait en partie** : *Built with*, *Limits*, *This repository*, *License*. Pas de *How to run* : le code est privé, et l'encadré du haut le dit. |
| C20 | Basse | Pastilles vides dans les SVG | **fait** |
| C21 | Basse | SVG sans `<desc>`, classes inutiles | **fait** (et vérifié par un test) |
| C22 | Basse | Pastilles dimensionnées pour le français | **fait** : chaque pastille est recalculée sur le texte réel, rendu vérifié avec Chromium |
| C23 | Basse | Police IBM Plex non incorporée | **non fait** : rendu vérifié avec la police de repli, qui est lisible. Vectoriser les textes alourdirait les SVG. |
| C24 | Basse | Français dans les visuels anglais, note mal placée | **fait** pour le schéma (`names "lit" (bed)`) et la note, déplacée sous la démo. La démo montre les vrais libellés de l'appli, en français, et c'est désormais signalé. |
| C25 | Basse | Démo numérotée de 1 à 5, schéma de 1 à 6 | **non fait** : la démo est un enregistrement, il faudrait la réexporter (même chantier que C6). |
| C26 | Basse | Alt français sur le schéma anglais | **fait** (via C5) |
| C27 | Basse | URL non canonique | **fait** dans le README anglais (`/en/?p=…`). Pour le champ homepage, voir plus bas. |
| C28 | Basse | Messages de commit hétérogènes | **non fait** : il faudrait réécrire l'historique de `main`, ce qui est interdit. Les nouveaux commits sont en anglais. |
| C29 | Basse | Quatre identités dans l'historique, dont l'adresse de l'école | **non fait** : même raison (réécriture interdite). Un `.mailmap` republierait les adresses ; je ne l'ajoute pas. |
| C30 | Basse | Ni tag ni release | **à valider par Anthony** : geste plus bas |
| C31 | Basse | Anciens GIF lourds dans l'historique | **non fait** : réécriture interdite |
| C32 | Basse | Le remplissage déborde du canapé | **fait** : assumé dans *Limits* (le remplissage suit la boucle, pas le bord exact) |
| C33 | Basse | Rédaction maladroite (« turns green when releasing… », titres familiers) | **fait** |

## Réglages GitHub proposés (je n'ai rien changé)

- **Description** : `Mixed reality app for Meta Quest: trace around a real object, on-device YOLO11 names it, then you color it in. Showcase (code is private).`
- **Topics** : `meta-quest`, `mixed-reality`, `showcase`, `unity`, `unity6`, `meta-xr-sdk`, `hand-tracking`, `passthrough`, `yolo`, `yolo11`, `instance-segmentation`, `onnx`, `unity-inference-engine`
- **Site** : `https://ingevision.cloud/en/?p=color-your-reality` (URL canonique)
- Commande, à lancer seulement après validation :
  `gh api -X PATCH repos/anthohunt/color-your-reality-showcase -f homepage='https://ingevision.cloud/en/?p=color-your-reality' -f description='…'`, puis
  `gh api -X PUT repos/anthohunt/color-your-reality-showcase/topics -f 'names[]=meta-quest' …`

## Gestes à valider par Anthony

1. Avant de fusionner `revue-0212` : retirer `.claude/settings.json` et ajouter `.claude/` au `.gitignore` (C4). Supprimer aussi `docs/audit-0212.md` et ce fichier si la vitrine doit rester épurée.
2. Après la fusion, supprimer les branches `refonte`, `claude/revue-color-reality-0qf912` et `revue-0212` (C16).
3. Taguer l'état publié de la vitrine, par exemple `showcase-2026-12`, sans release binaire (C30).
4. Relire les phrases marquées « à valider » : rôle (C3), licence et propriété des images (C8), rôle du scan (C12), test en échec (C13), date de l'état (C14), matériel (C9).
5. **Production, ingevision.cloud** : recopier `docs/architecture.svg` et `docs/architecture.fr.svg` dans `/fiches/git/img/color-your-reality/` (fichiers `docs_architecture*.svg`) et régénérer la fiche depuis le nouveau README. Aligner le slogan de la fiche (« you draw, the app colors ») sur celui du dépôt (« you color it in »). Donner à la fiche sa propre og:image : une vraie image de `docs_demo.webp.poster.webp` au lieu de `boucle-poster-en.jpg` (C18).
6. Médias à produire : un extrait filmé au casque sur un vrai objet (C1), un export de la démo en 1280 px avec la vidéo complète hébergée sous /clips/ (C6, C25), et des mesures de latence et de fps (C2).
