**English** · [Français](README.fr.md)

# Color Your Reality

**Draw the outline of a real object in a Meta Quest headset: the app names it, then you color it in.** Everything runs on the headset, object recognition included.

> This is a showcase repository. The app's code and builds stay in the school's private repository, so there is nothing to install from here: this page shows what the app does, how it is built and where it stands. Built by Anthony Hunt at the school.

![Real run in the Meta XR Simulator: the right hand traces around a chair and a sofa, YOLO names them, the left hand touches each shape and it fills with color, while the architecture lights up step by step](docs/demo.webp)

<details><summary>French version</summary>

![Vraie exécution dans le Meta XR Simulator : la main droite trace autour d'une chaise et d'un canapé, YOLO les nomme, la main gauche touche chaque forme qui se colorie, pendant que l'architecture s'allume étape par étape](docs/demo.fr.webp)

</details>

*Tracing around a chair and a sofa, naming them, touching them to color them in, in the Meta XR Simulator (virtual living room). The app's labels are in French.*

## How it works

- **Draw.** Right hand, thumb and index pinch held: trace around an object. When the end of the stroke is close enough to its start, the marker turns green and a sound plays: releasing the pinch then closes the loop. With controllers, the trigger replaces the pinch.
- **Name.** YOLO11n-seg reads the headset camera image; the segmentation mask that best covers the loop gives the object's name, in French (*lit* for a bed). Only objects from the model's classes get a name (bed, chair, screen, table…).
- **Color.** Left hand: touch the shape to fill it with the current material. Thumb and little finger: next material.
- **Edit.** Thumb and little finger on the right hand cycle through Draw, Erase (the part the pinch passes over) and Delete (the whole shape). A label above each hand shows its current tool.
- **Hide.** The left controller's menu button, or the left hand's system gesture, hides or shows the outlines; the color stays.
- **Resume.** Shapes, strokes and paint are saved on the headset, anchored to the room. At launch: resume or start a new room.

## Architecture

![Color Your Reality architecture: the right hand draws a contour, YOLO11n-seg names it from the headset camera image, the left hand colors the shape, the state is saved on the headset; the APK reaches the headset fleet through a school file share and Meta Horizon Managed Services](docs/architecture.svg)

<details><summary>French version</summary>

![Architecture de Color Your Reality : la main droite dessine un contour, YOLO11n-seg le nomme à partir de l'image de la caméra du casque, la main gauche colorie la forme, l'état est enregistré dans le casque ; l'APK rejoint la flotte de casques par un partage de fichiers de l'école et Meta Horizon Managed Services](docs/architecture.fr.svg)

</details>

The room scan (QuestRoomScan) gives the 3D volume the saved shapes are anchored to. Rollout: the APK goes on a school file share, and Meta Horizon Managed Services (HMS), Meta's fleet management service, installs it on the headsets.

## Status

State as of October 2026.

- **Headsets.** Version 1.5.8 is published to the school's Quest fleet through Meta Horizon Managed Services. Version 1.5.9 (hand labels) is on one test headset.
- **Tests.** 90 of 91 Unity editor tests (EditMode) pass. Play-mode scenarios run on the Meta XR Simulator; controller gestures and the menu button are checked on a real headset.
- **History.** Up to 1.4.3 the app detected objects by itself in the room scan; outlines came out slow and ragged, so later versions let the user draw them.

## Limits

- The demo above is recorded in the Meta XR Simulator on a PC, not filmed in a headset.
- Only objects from the model's classes get a name; anything else stays a colored shape without a name.
- The fill follows the drawn loop, not the object's exact edge: a loose loop spills onto the floor or nearby objects.
- One editor test fails; play-mode checks are run by hand.
- No latency or recognition-rate figures are published yet.

## Built with

| Component | Role | Link |
|---|---|---|
| Unity 6 | Engine, Android (Quest) build | [unity.com](https://unity.com/releases/unity-6) |
| Meta XR SDK | Hand tracking, passthrough, headset camera | [developers.meta.com](https://developers.meta.com/horizon/documentation/unity/unity-gs-overview/) |
| QuestRoomScan | Room scan | [genesisinteractive/QuestRoomScan](https://github.com/genesisinteractive/QuestRoomScan) |
| Unity Inference Engine | Runs the ONNX model on the headset GPU | [docs.unity3d.com](https://docs.unity3d.com/Packages/com.unity.ai.inference@latest) |
| YOLO11n-seg (Ultralytics, AGPL-3.0) | Object segmentation and naming | [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) |

## This repository

- `README.md`, `README.fr.md`: this page in English and French.
- `docs/`: demo animations and architecture diagrams, in both languages.
- `tests/`: checks run by GitHub Actions on every push (local links and images, valid diagrams, image weight, both READMEs kept in step).

Run the checks locally with `python -m unittest discover -s tests -v` (Python 3.10+, no dependencies).

## License

No license is granted: the texts and images are © Anthony Hunt, all rights reserved. The app's code belongs to the school.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/en/?p=color-your-reality) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
