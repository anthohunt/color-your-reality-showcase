[English](README.md) · **Français**

# Color Your Reality

**Dessiner le contour d'un objet réel dans un casque Meta Quest : l'application le nomme, puis on le colorie.** Tout tourne dans le casque, reconnaissance de l'objet comprise.

> Ce dépôt est une vitrine. Le code et les builds de l'application restent dans le dépôt privé de l'école ; il n'y a donc rien à installer ici : cette page montre ce que fait l'application, comment elle est construite et où elle en est. Réalisé par Anthony Hunt à l'école.

![Vraie exécution dans le Meta XR Simulator : la main droite trace autour d'une chaise et d'un canapé, YOLO les nomme, la main gauche touche chaque forme qui se colorie, pendant que l'architecture s'allume étape par étape](docs/demo.fr.webp)

<details><summary>Version anglaise</summary>

![Real run in the Meta XR Simulator: the right hand traces around a chair and a sofa, YOLO names them, the left hand touches each shape and it fills with color, while the architecture lights up step by step](docs/demo.webp)

</details>

*Tracer autour d'une chaise et d'un canapé, les nommer, les toucher pour les colorier, dans le Meta XR Simulator (salon virtuel). Les libellés de l'application sont en français.*

## Fonctionnement

- **Dessiner.** Main droite, pincement pouce et index maintenu : on trace autour d'un objet. Quand la fin du trait revient assez près de son début, le marqueur passe au vert et un son retentit : relâcher le pincement ferme alors la boucle. Aux manettes, la gâchette remplace le pincement.
- **Nommer.** YOLO11n-seg lit l'image de la caméra du casque ; le masque de segmentation qui recouvre le mieux la boucle donne le nom de l'objet (par exemple « lit »). Seuls les objets des classes du modèle reçoivent un nom (lit, chaise, écran, table…).
- **Colorier.** Main gauche : toucher la forme la remplit du matériau en cours. Pouce et auriculaire : matériau suivant.
- **Retoucher.** Pouce et auriculaire de la main droite font défiler Dessiner, Effacer (la partie balayée par le pincement) et Supprimer (la forme entière). Une étiquette au-dessus de chaque main indique son outil.
- **Masquer.** Le bouton menu de la manette gauche, ou le geste système de la main gauche, masque ou affiche les contours ; la couleur reste.
- **Reprendre.** Formes, traits et couleurs sont enregistrés dans le casque, ancrés à la pièce. Au lancement : reprendre ou repartir d'une pièce neuve.

## Architecture

![Architecture de Color Your Reality : la main droite dessine un contour, YOLO11n-seg le nomme à partir de l'image de la caméra du casque, la main gauche colorie la forme, l'état est enregistré dans le casque ; l'APK rejoint la flotte de casques par un partage de fichiers de l'école et Meta Horizon Managed Services](docs/architecture.fr.svg)

<details><summary>Version anglaise</summary>

![Color Your Reality architecture: the right hand draws a contour, YOLO11n-seg names it from the headset camera image, the left hand colors the shape, the state is saved on the headset; the APK reaches the headset fleet through a school file share and Meta Horizon Managed Services](docs/architecture.svg)

</details>

Le scan de la pièce (QuestRoomScan) fournit le volume 3D auquel les formes enregistrées sont ancrées. Diffusion : l'APK est déposé sur un partage de fichiers de l'école, puis Meta Horizon Managed Services (HMS), le service de gestion de flotte de Meta, l'installe sur les casques.

## État

État d'octobre 2026.

- **Casques.** La version 1.5.8 est publiée sur la flotte de casques Quest de l'école par Meta Horizon Managed Services. La version 1.5.9 (étiquettes des mains) est sur un seul casque de test.
- **Tests.** 90 tests de l'éditeur Unity (EditMode) sur 91 passent. Les scénarios en mode jeu tournent sur le Meta XR Simulator ; les gestes aux manettes et le bouton menu se vérifient au casque.
- **Historique.** Jusqu'à la 1.4.3, l'application détectait seule les objets dans le scan de la pièce ; les contours sortaient lents et irréguliers, alors les versions suivantes laissent l'utilisateur les dessiner.

## Limites

- La démo ci-dessus est enregistrée dans le Meta XR Simulator sur PC, pas filmée au casque.
- Seuls les objets des classes du modèle reçoivent un nom ; les autres restent une forme coloriée sans nom.
- Le remplissage suit la boucle dessinée, pas le bord exact de l'objet : une boucle trop large déborde sur le sol ou les objets voisins.
- Un test de l'éditeur échoue ; les vérifications en mode jeu se font à la main.
- Aucun chiffre de latence ni de taux de reconnaissance n'est encore publié.

## Composants

| Composant | Rôle | Lien |
|---|---|---|
| Unity 6 | Moteur, build Android (Quest) | [unity.com](https://unity.com/releases/unity-6) |
| Meta XR SDK | Suivi des mains, passthrough, caméra du casque | [developers.meta.com](https://developers.meta.com/horizon/documentation/unity/unity-gs-overview/) |
| QuestRoomScan | Scan de la pièce | [genesisinteractive/QuestRoomScan](https://github.com/genesisinteractive/QuestRoomScan) |
| Unity Inference Engine | Exécute le modèle ONNX sur le GPU du casque | [docs.unity3d.com](https://docs.unity3d.com/Packages/com.unity.ai.inference@latest) |
| YOLO11n-seg (Ultralytics, AGPL-3.0) | Segmentation et nom des objets | [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) |

## Ce dépôt

- `README.md`, `README.fr.md` : cette page en anglais et en français.
- `docs/` : animations de démo et schémas d'architecture, dans les deux langues.
- `tests/` : vérifications lancées par GitHub Actions à chaque push (liens et images locaux, schémas valides, poids des images, deux README alignés).

Lancer les vérifications en local : `python -m unittest discover -s tests -v` (Python 3.10+, sans dépendance).

## Licence

Aucune licence n'est accordée : les textes et images sont © Anthony Hunt, tous droits réservés. Le code de l'application appartient à l'école.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/?p=color-your-reality) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
