# Megazillo

[English](README.md) | **Français**

[![Maquette 3D](https://img.shields.io/badge/maquette_3D-en_ligne-f2a93b)](https://docteurzoidberg.github.io/megazillo/?lang=fr)
[![Zilloscope](https://img.shields.io/badge/Zilloscope-projet-887f53)](https://docteurzoidberg.github.io/zilloscope-docs/fr/)
[![ESPHome](https://img.shields.io/badge/ESPHome-hub75-18bcf2)](https://esphome.io/components/display/hub75/)
[![Code : MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Docs : CC BY 4.0](https://img.shields.io/badge/docs_%26_conception-CC_BY_4.0-lightgrey)](LICENSE-CC-BY-4.0.md)

*Un projet [Zilloscope](https://docteurzoidberg.github.io/zilloscope-docs/fr/).* Afficheur mural à LED : 6 panneaux HUB75 64×32 P2,5 (192 × 64 pixels,
480 × 160 mm), piloté par un ESP32-S3 sous ESPHome, intégré à Home Assistant. Boîtier imprimé sur Snapmaker U1,
style rétro / militaire, cadre kaki, façade en acrylique fumé.

<a href="https://docteurzoidberg.github.io/megazillo/?lang=fr"><img src="docs/images/render-hero.webp" alt="Megazillo accroché au mur : cadre kaki, façade fumée, l'écran affiche l'heure et un spectre" width="100%"></a>

<sub>Rendu Blender du design Fusion. **[Ouvrir la maquette 3D interactive](https://docteurzoidberg.github.io/megazillo/?lang=fr)** : assemblée ou éclatée, chaque pièce nommée.</sub>

## En bref

| | |
|---|---|
| **Écran** | 192 × 64 pixels RVB (12 288 LED), 480 × 160 mm, 6 panneaux HUB75 P2,5 64×32 |
| **Boîtier** | 502 × 182 × 48 mm, accroché au mur par 2 trous de serrure |
| **Contrôleur** | Waveshare ESP32-S3-RGB-Matrix, 16 Mo de PSRAM octale |
| **Firmware** | ESPHome `hub75`, double tampon 8 bits, 30 à 50 images/s, depuis [zilloscope-sdk](https://github.com/docteurzoidberg/zilloscope-sdk) |
| **Alimentation** | 5 V pris sur l'alimentation du PC, embase LP-16 4 pôles, ~40 W au pire réaliste |
| **Impression** | Snapmaker U1 : cadre en PETG kaki en 4 pièces, fond en PETG noir en 3, aucune vis visible en façade |

<table>
<tr>
<td width="33%"><img src="docs/images/effect-clock.webp" alt="Écran horloge"></td>
<td width="33%"><img src="docs/images/effect-weather.webp" alt="Écran météo"></td>
<td width="33%"><img src="docs/images/effect-aliens.webp" alt="Effet aliens"></td>
</tr>
</table>

<sub>Quelques écrans et effets du firmware, capturés sur son simulateur (zilloscope-sdk).</sub>

**État (2026-12-10)** : 3 dalles MuenLed et le contrôleur Waveshare reçus et mesurés ; boîtier conçu dans Fusion
(description technique : [`docs/fr/enclosure.md`](docs/fr/enclosure.md)), barrettes de liaison et patron de perçage
prêts à imprimer, pièces du boîtier pas encore imprimées ; les 3 autres dalles seront commandées une fois les premières
validées. Le firmware de zilloscope-sdk est flashé sur la carte Waveshare et tourne sur les 3 dalles reçues (rangée du haut).

Ce dépôt couvre le matériel : études, fiches des composants, boîtier, montage. Le logiciel est ailleurs (ci-dessous).
Chaque document existe en anglais et en français (`docs/fr/`, `README.fr.md`).

## Logiciel

Le firmware ESPHome, le simulateur WebAssembly, la carte Home Assistant `zilloscope-card` et l'add-on
« Zilloscope Cast » (relais E1.31, diffusion DLNA) sont dans le socle zilloscope :
[**zilloscope-sdk**](https://github.com/docteurzoidberg/zilloscope-sdk), documenté dans la [**documentation Zilloscope**](https://docteurzoidberg.github.io/zilloscope-docs/fr/). Megazillo y est le projet
[`projects/megazillo/`](https://github.com/docteurzoidberg/zilloscope-sdk/tree/main/projects/megazillo) :

| Dans `zilloscope-sdk` | Contenu |
|---|---|
| [`projects/megazillo/esphome/devices/megazillo-waveshare.yaml`](https://github.com/docteurzoidberg/zilloscope-sdk/blob/main/projects/megazillo/esphome/devices/megazillo-waveshare.yaml) | configuration de l'appareil (carte Waveshare, `hub75`, PSRAM) |
| [`projects/megazillo/esphome/devices/megazillo.yaml`](https://github.com/docteurzoidberg/zilloscope-sdk/blob/main/projects/megazillo/esphome/devices/megazillo.yaml) | écrans, modes et effets, lus aussi par le simulateur |
| [`projects/megazillo/esphome/components/`](https://github.com/docteurzoidberg/zilloscope-sdk/tree/main/projects/megazillo/esphome/components) | écrans (`megazillo_screens`) et effets (`megazillo_effects`) en 192 × 64 |
| [`projects/megazillo/home-assistant/`](https://github.com/docteurzoidberg/zilloscope-sdk/tree/main/projects/megazillo/home-assistant) | tableau Home Assistant |
| `components/`, `sim/`, `web/`, `addon/`, `tools/` | code commun : cœur, simulateur, carte, add-on, outils |

Pages utiles de la documentation : [qu'est-ce que Zilloscope](https://docteurzoidberg.github.io/zilloscope-docs/fr/user/start/what-is-zilloscope),
[flasher le firmware](https://docteurzoidberg.github.io/zilloscope-docs/fr/user/firmware/flash), [Home Assistant](https://docteurzoidberg.github.io/zilloscope-docs/fr/user/home-assistant/overview),
[l'add-on Zilloscope Cast](https://docteurzoidberg.github.io/zilloscope-docs/fr/user/home-assistant/cast-addon), [guide du développeur](https://docteurzoidberg.github.io/zilloscope-docs/fr/dev/start/overview).

Ici ne reste que `firmware/devices/radar-test.yaml`, essai autonome du radar LD6004
(`docs/fr/presence-radar-test.md`).

## Structure du dépôt

```
docs/            documents en anglais ; docs/fr : leur version française (études, fiches matériel, radar…)
design/          scripts Fusion du boîtier (design/fusion), maquette Blender et page 3D qui en dérivent, animations
print/           fichiers d'impression (3MF) et leurs recettes ou générateurs
enclosures/      autres boîtiers pour le même écran : radio des années 60, maquettes de style
firmware/        README.fr.md (où est le firmware), devices/radar-test.yaml : essai autonome du radar
media/           GIF des animations, ignorés par git
```

## Documents

| Fichier | Contenu |
|---|---|
| `docs/fr/feasibility-study.md` | l'étude : contrôleur, mémoire, fps, panneaux, alimentation, boîtier |
| `docs/fr/enclosure.md` | **description technique du boîtier** : cotes, pièces, jonctions, fond, flancs, fixation murale, visserie, montage, fichiers |
| `enclosures/README.fr.md` | autres boîtiers pour le même écran : une radio des années 60 avec ses fichiers d'impression, six maquettes de style |
| `docs/fr/optional-features.md` | fonctions optionnelles : capteurs sur un ESP secondaire, radar de présence LD6004 |
| `docs/fr/presence-radar-test.md` | essai du radar de présence LD6004 |
| `docs/fr/hardware/waveshare-esp32-s3-rgb-matrix/specs.md` | le contrôleur : module, brochage HUB75, alimentation, cotes |
| `docs/fr/hardware/panel-p2.5-64x32/specs.md` | cotes du panneau (Waveshare) et fixations du modèle Adafruit 5036 |
| `docs/fr/hardware/hlk-ld6004/specs.md` | radar de présence 60 GHz HLK-LD6004 |
| `docs/fr/hardware/insert-m3-hangtife/specs.md` | inserts à chaud M3 Hangtife : règle de perçage des logements |
| `docs/fr/hardware/fuse-holder-5x20/specs.md` | porte-fusible de panneau 5 × 20 de la plaque de flanc à fusible |

Chaque document de `docs/fr/` a sa version anglaise dans `docs/`, même chemin sans `fr/`. Chaque dossier `docs/hardware/*/sources/` a un `README.md` qui liste les documents d'origine (schémas, plans, modèles
3D, pages) avec l'URL de chacun ; ces documents de tiers ne sont pas dans ce dépôt.

## Conception

<img src="docs/images/render-exploded.webp" alt="Vue éclatée : fond et ses puits, panneaux, cadre en 4 pièces, acrylique fumé, plaques de flanc, embase LP-16 et visserie" width="100%">

<sub>Vue éclatée, depuis l'arrière : fond, panneaux et leurs barrettes, cadre en 4 pièces, acrylique fumé ; plaques de flanc et embase LP-16 sur les côtés.</sub>

Le boîtier se conçoit dans Fusion seulement ; tout le reste en dérive :

```mermaid
flowchart LR
  F["Design Fusion<br/>megazillo"] -->|export_mockup_parts.py| E["Export Fusion<br/>maillages + pièces"]
  E -->|build_enclosure_d.py| B["Maquette Blender<br/>enclosure-d.blend"]
  B -->|export_mockup.py| G["megazillo.glb"]
  G -->|GitHub Actions| P["Page 3D<br/>GitHub Pages"]
  B -->|render_readme.py| R["Rendus du README"]
  F -->|3MF| S["recettes d'impression"] -->|impression-3d| M["3MF pour la U1"]
```

Câblage de l'alimentation (distribution en étoile, un WAGO 221-415 par polarité) :

```mermaid
flowchart LR
  PSU["Alimentation du PC<br/>2 × Molex 5 V"] -->|"2 paires +5 V / GND"| LP["Embase LP-16<br/>4 pôles"]
  LP -->|"1 fusible par paire, puis un Y"| W["2 × WAGO 221-415<br/>+5 V et GND"]
  W -->|3 câbles en Y| PN["6 panneaux<br/>(2 par câble)"]
  W --> C["Contrôleur Waveshare"]
  C -->|HUB75| PN
```

| Fichier | Contenu |
|---|---|
| `design/blender/fusion_export/` | export des pièces du design Fusion (`export_mockup_parts.py`) : source de la maquette Blender |
| `design/blender/enclosure-d.blend` | maquette Blender du boîtier, montée et éclatée, reconstruite depuis l'export Fusion |
| `design/blender/scripts/build_enclosure_d.py` | script qui reconstruit la maquette depuis l'export Fusion |
| `design/blender/scripts/export_mockup.py` | export de la maquette vers la page 3D (`design/mockup/megazillo.glb`) |
| `design/blender/scripts/render_readme.py` | rendus de ce README (`docs/images/`), faits dans Blender depuis la maquette |
| `design/fusion/megazillo.f3z` | archive Fusion du design du boîtier (version 39), avec sa chronologie, ses paramètres et les modèles externes utilisés (visserie, dalle, contrôleur…) |
| `design/fusion/scripts/controller_model.py` | script Fusion du modèle d'encombrement du contrôleur Waveshare (plan 2D + photos) |
| `design/fusion/scripts/*.py` | scripts des designs Fusion `megazillo` (boîtier) et `megazillo-test-coupons` (épreuves, patron de perçage) : cadre et sa coupe en 4 pièces, flancs et LP-16, acrylique, dalles et contrôleur, fond, barrettes, visserie ; rôle de chacun dans `docs/fr/enclosure.md` § 13 |
| `print/` | fichiers d'impression : barrettes de liaison et patron de perçage (`print/fit-coupons/`) ; voir `print/README.fr.md` |
| `design/mockup/` | page 3D assemblé / éclaté, français et anglais (three.js), [en ligne](https://docteurzoidberg.github.io/megazillo/?lang=fr) ; voir son `README.fr.md` |
| `design/blender/models/lp16/` | maillages du LP-16 exportés de Fusion (ancienne maquette ; l'embase vient maintenant de l'export Fusion) |

## Choix principaux

- **Contrôleur** : Waveshare ESP32-S3-RGB-Matrix (PSRAM octale 16 Mo).
- **Firmware** : ESPHome `hub75`, pilote `esp-hub75` ≥ 0.4.0, 8 bits en double tampon dans la PSRAM, 30-50 fps.
  Écrans et effets dans `projects/megazillo/` du socle zilloscope, compilés aussi en WebAssembly pour le simulateur
  et la carte HA.
- **Affichage dans HA** : la carte `zilloscope-card` recalcule les images de l'appareil à partir de son état
  (aucune image ne transite), sauf en mode stream où le relais lui sert le flux E1.31.
- **Alimentation** : 5 V depuis 2 câbles Molex de l'alimentation du PC, entrée LP-16 4 pôles sur le flanc droit,
  ~40 W au pire réaliste, luminosité plafonnée par le firmware.
- **Boîtier** : 502 × 182 × 48, cadre PETG kaki en 4 pièces (coupes à ±96, languettes et clés en queue
  d'aronde, aucune vis en façade), acrylique fumé contre les LED, dalles vissées par 4 vis sur un fond en 3 pièces
  vissé au cadre, LP-16 sur le flanc droit, accroché au mur par 2 trous de serrure. Détail : `docs/fr/enclosure.md`.

## Licence

Scripts et code de la page 3D : MIT (`LICENSE`). Documents, fichiers de conception et d'impression : CC BY 4.0
(`LICENSE-CC-BY-4.0.md`). Les modèles 3D de tiers du design gardent leur propre licence (liste dans ce fichier).
