# Boîtier de Megazillo : description technique

[English](../enclosure.md) | **Français**

État au 2026-12-22 : design Fusion « megazillo » **version 39** (depuis la version 25 : plaque à fusible, centrée et
basse ; monture du haut-parleur ; pieds muraux ; supports de WAGO enfoncés dans le fond), épreuves, aides au collage et
patron de perçage dans « megazillo-test-coupons » **version 9** (dossier Fusion `megazillo/`). Les cotes viennent des paramètres utilisateur du design (noms entre crochets droits,
ex. `out_w`). La maquette Blender (`design/blender/`) et la page 3D « Megazillo éclaté » sont reconstruites depuis ce
design (§ 13).

Repère utilisé partout : **x** vers la droite vu de face, **z** vers le haut, **y** de la façade (y = 0) vers le mur
(y = 48). Origine au centre de la façade. Cotes en mm.

## 1. Vue d'ensemble

```
                         vue de face (502 × 182)
 ╭───────────────────┬──────────────────────┬───────────────────╮
 │ ┌───────────────┐ │ ┌──────────────────┐ │ ┌───────────────┐ │
 │ │  dalle 1      │ │ │  dalle 2         │ │ │  dalle 3   ◄──┼─┼── contrôleur
 │ ├───────────────┤ │ ├──────────────────┤ │ ├───────────────┤ │   (dos, entrée
 │ │  dalle 4      │ │ │  dalle 5         │ │ │  dalle 6      │ │    HUB75)
 │ └───────────────┘ │ └──────────────────┘ │ └───────────────┘ │ ◄ LP-16
 ╰───────────────────┴──────────────────────┴───────────────────╯   (flanc droit)
        x = −80 ─────┘                      └───── x = +80
        coupes du fond, sur les joints des dalles ; cadre coupé à x = ±96
```

- 6 dalles P2,5 64 × 32 (160 × 80) bord à bord, en 3 colonnes × 2 rangées : 480 × 160 de surface allumée
  (192 × 64 pixels). La rangée du bas est retournée de 180°.
- Façade : un acrylique gris fumé de 3 mm, une seule pièce, PLEXIGLAS GS Grey 7C83 (21 % de transmission
  lumineuse, assez sombre pour cacher les dalles éteintes), directement contre les LED. Il n'y a pas de grille
  alvéolée (abandonnée le 2026-12-09).
- Cadre PETG kaki en 4 pièces, avec une bordure visible de 10 mm. Seules les arêtes avant sont arrondies ; le dos
  est plat contre le mur.
- Fond PETG noir en 3 pièces logées dans le cadre. Les dalles sont vissées au fond, qui est vissé au cadre.
- Flancs : une plaque pleine à gauche ; à droite, une plaque à bossage portant l'embase LP-16 de l'alimentation
  et son porte-fusible (une version sans fusible reste dans le modèle, masquée).
- Fixation murale : 2 trous de serrure dans le fond.

## 2. Cotes générales et empilement en profondeur

| Élément | Cote | Paramètres |
| --- | --- | --- |
| Encombrement | 502 × 182 × 48 | `out_w`, `out_h`, `depth` |
| Angles de façade | R 14 ; arêtes avant R 5, arêtes arrière vives | `corner_r`, `edge_r` |
| Bordure visible | 10 (fenêtre 482 × 162, 1 mm au-delà de la surface allumée) | `border`, `win_w`, `win_h` |
| Paroi derrière la bande avant | 3 (cavité aux angles R 11) | `wall` |
| Lèvre devant l'acrylique | 3 | `lip_t` |
| Rainure de l'acrylique | 3,2 de profondeur, 0,6 de jeu par côté (489,2 × 169,2 : marge pour une plaque sciée commandée à 488 × 168) | `slot_t`, `acr_clear` |
| Acrylique | 488 × 168 × 3, recouvrement de 3 sous la lèvre | `acr_w`, `acr_h`, `acr_t`, `acr_overlap` |
| Logement des dalles | 480,4 × 160,4 × 14,5 (0,2 de jeu par côté) | `pocket_w`, `pocket_h`, `panel_t` |
| Fond | 4 d'épaisseur, de y = 44 à 48, 0,3 de jeu contre les parois | `cover_t`, `cover_clr` |

```
 façade                                                               mur
 y = 0   3   6,2          20,7     27,9                40,7   44    48
 │ lèvre│acryl.│   dalles    │ carte  │  câbles (20 mm)    │marge│fond│
 ├──────┼──────┼─────────────┼────────┼────────────────────┼─────┼────┤
 │  3   │ 3,2  │    14,5     │  7,2   │                    │  3  │ 4  │
 └──────┴──────┴─────────────┴────────┴────────────────────┴─────┴────┘
 └──────── bande avant pleine (band_d = 20,7) ┘└──────── cavité ────────┘
```

La profondeur de 48 (`depth`) se calcule ainsi : dos des dalles à 20,7 (`band_d`), point le plus en arrière du
contrôleur à 27,9 (connecteur SPK), 20 mm de câbles, 3 de marge, fond de 4. `panel_t` = 14,5 a été mesuré à la
règle sur les dalles MuenLed reçues ; c'est le dos plat de la dalle, sans ses ergots de 3
(`docs/fr/hardware/panel-p2.5-64x32/specs.md`).

## 3. Cadre

### Pièces

L'acrylique (488) ne passe pas par le logement des dalles (480,4) : le cadre doit donc s'ouvrir. Il est coupé à
x = ±96 (`frame_cut`). Entre les deux coupes il ne reste que les bordures, d'où 4 pièces.

Les coupes du cadre sont décalées de 16 par rapport aux joints des dalles et du fond (x = ±80), pour éviter une
charnière (décision du 2026-12-10, fond déjà imprimé) : à x = ±80, les barres du cadre font la liaison ; à x = ±96,
ce sont les dalles et le fond, vissés ensemble à cet endroit par les puits d'angle. ±96 tombe au fond d'une cannelure
(multiple du pas de 16) et laisse les clés (x de 84 à 108) à l'écart des colonnes du fond (±40 et ±130).

| Pièce | Dimensions (x × z × y) | Volume du modèle |
| --- | --- | --- |
| `frame_left`, `frame_right` (en C) | 155 × 182 × 48 | 129,0 cm³ chacune |
| `frame_top`, `frame_bottom` (barres) | 199,7 × 15,3 × 48 (192 + 2 languettes) | 56,6 cm³ chacune |
| `key_1` à `key_4` (clés) | 24 × 6 × 6 | 0,6 cm³ chacune |

Toutes les pièces tiennent sur le plateau de la U1 (≤ 250 × 250).

### Jonctions invisibles

Les jonctions ne montrent aucune vis en façade (contrainte de style, `CLAUDE.md`).

| Élément | Cotes | Paramètres |
| --- | --- | --- |
| Languette des barres dans une rainure des côtés | 3 (z) × 4 (x), de y = 7,2 à 13,7, à z = ±85,6 ; jeu 0,15 par côté | `tongue_*` |
| Clés en queue d'aronde, glissées par l'arrière dans la bande | 24 de long, 6 aux bouts, 3 au col, 6 de profondeur depuis le dos de la bande ; à z = ±84,1 ; jeu −0,05 par côté, soit des clés plus larges de 0,1 que leur logement (clé 6 de l'épreuve des cannelures, 2026-12-10 : les logements imprimés sortent un peu petits) | `key_*`, `key_fit` |
| Rainure en V en façade, sur chaque coupe | 2 de large, 1 de profondeur ; désormais dans la cannelure qui passe sur chaque coupe (ci-dessous) | `vgroove_w`, `vgroove_d` |

### Colonnes des vis du fond

Les 12 colonnes partent des parois haute et basse et portent chacune un insert M3 pour le fond.

- 8 colonnes rectangulaires de 10 de large, à x = ±40 et ±130, avec l'axe de vis à z = ±80,7 (`boss_w`,
  `cover_x_in`, `cover_x_mid`, `cover_screw_z`). Ces positions évitent les puits et les appuis du fond.
- 4 colonnes d'angle qui suivent l'arrondi : arc à 0,5 dans la paroi (`corner_col_r` = 11,5), accroché aux deux
  parois. Leur vis est sur la diagonale, à x = ±239,6, z = ±79,6, à 7 du bord arrondi du fond (`cover_screw_c`).
- Les colonnes ont deux hauteurs. La partie hors du logement des dalles descend jusqu'à la bande avant. La partie
  au-dessus du bord des dalles (environ 4,5, à cause des bordures de 10) s'arrête à 4 du dos des dalles (`boss_gap`).
- Les vis sont à 7 du bord du fond (`cover_screw_m`). Chaque logement d'insert fait Ø 4,3 × 6, avec un perçage de
  12 depuis l'assise du fond (`insert_d`, `insert_p`, `boss_hole_p`).

### Fenêtres de flanc

Chaque flanc a une feuillure pour sa plaque, avec une fenêtre de 24 × 126 au milieu (`side_win_w`, `side_win_h`).
Elle est creusée à travers la bande avant jusqu'au logement des dalles (`side_win_d` = 10,8), pour laisser passer
les fils de l'embase. Sous la feuillure, des piliers et une nervure côté mur portent 4 logements d'inserts M3
borgnes par flanc, à y = 26,5 ± 12 et z = ±68 (7 de profondeur, `side_hole_p`).

### Relief : cannelures

Décision du 2026-12-10, après des rendus de concept, kaki conservé : le dessus et le dessous du cadre sont cannelés.
Chaque cannelure part du mur, passe sur le dessus (ou le dessous), l'arrondi R5 et toute la bordure de façade
jusqu'à la fenêtre. Le pas divise `frame_cut` : chaque coupe tombe au fond d'une cannelure et disparaît dans le
motif ; la cannelure englobe aussi la rainure en V.

| Élément | Cotes | Paramètres |
| --- | --- | --- |
| Cannelures | 29 par face, 4 de large, 0,9 de profondeur, pas de 16, centrées sur x = 0, la dernière à x = ±224, hors des coins R14 (`flute_x_max` = 230) ; d'abord 2,5 au pas de 5, espacées et élargies à la demande | `flute_w`, `flute_d`, `flute_pitch`, `flute_x_max`, `flute_n` |
| Lèvre de façade au fond d'une cannelure | 2,1 (`lip_t` − `flute_d`) | |

Largeur, profondeur et pas sont des paramètres favoris, à régler d'après l'épreuve des cannelures
(`flute_coupon.py`, qui copie une tranche cannelée, `print/fit-coupons/flute_coupon.3mf`). `relief.py` les construit : une bande esquissée par
bordure (contour extérieur figé, contour intérieur décalé de `flute_d`), coupée sur `flute_w` dans les 4 pièces,
répétée le long de x.

## 4. Façade : acrylique et dalles

- L'acrylique est posé dans la rainure derrière la lèvre, au montage du cadre.
- Les dalles reposent contre l'acrylique, dans le logement. Rien ne les visse au cadre : le fond les tient.
- **Barrettes de liaison** (`panel_links.py`) : 10 barrettes de 23 × 8 × 3. Chacune a 2 tétons Ø 7,2 × 4,
  chanfreinés à 0,3, à 15 d'entraxe, **emmanchés en force** dans les bossages d'angle vides des dalles
  (jeu −0,2, `link_pin_fit` ; entraxe `link_pitch`). Les deux valeurs viennent des épreuves imprimées.
  - 8 barrettes horizontales franchissent les joints verticaux x = ±80, à z = ±7,5 et ±72,5 (7,5 des bords, `boss_edge_m`).
  - 2 barrettes verticales franchissent le joint des rangées, à x = ±232,5.
  - Le fond fermé, à 0,19 des puits d'angle, les empêche de sortir.
- Les bossages vides des dalles reçues sont **symétriques**, à 7,5 des deux bords. Ceux du modèle Adafruit 5036
  ne le sont pas : il reste donc de petits recouvrements entre le modèle et les barrettes ou les appuis
  (≈ 10 mm³ par téton, ≈ 26 mm³ par appui). Ils viennent du modèle, pas du boîtier.

## 5. Fond

### Pièces et fixation

Le fond est en 3 pièces coupées à x = ±80, avec 0,2 de jeu entre elles (`cover_gap`). Chaque pièce porte les
2 dalles de sa colonne.

| Pièce | Dimensions (x × z × y, puits compris) | Volume du modèle |
| --- | --- | --- |
| `cover_left` | 167,6 × 175,4 × 31,3 | 136,2 cm³ |
| `cover_middle` | 159,8 × 175,4 × 31,3 | 131,4 cm³ |
| `cover_right` (avec les supports de WAGO et la monture du haut-parleur) | 167,6 × 175,4 × 31,3 | 125,2 cm³ |

- Fixation au cadre : 4 FHC M3 × 12 par pièce, 12 en tout, avec des fraisures Ø 6,5 à 90° (`csk_d`), dans les
  inserts des colonnes.
- **Puits des vis des dalles** : 4 par dalle (aux coins), 24 en tout. Chaque puits est un tube Ø 10 qui va du fond
  au dos de la dalle, avec un alésage Ø 6,5 pour la tête de la CHC M3 × 12. Le fond du puits fait 5 : la vis entre
  de 7 dans l'insert de la dalle, qui accepte 10,5 d'après la mesure (`standoff_d`, `well_d`, `well_floor`,
  `panel_screw_l`, `panel_screw_e`).
- **Appuis au milieu des côtés de chaque dalle** :
  - grands côtés : colonne Ø 9,8 sur l'anneau du bossage central, et téton Ø 6,6 × 4 dans son trou
    (`boss_col_d`, `boss_pin_d`, `boss_pin_l`) ;
  - petits côtés : colonne Ø 7 percée Ø 2,6 × 3,5 pour l'ergot de la dalle, qui aligne la dalle au vissage
    (`pin_col_d`, `pin_hole_d`, `pin_hole_p`) ;
  - 12 appuis de chaque sorte.

### Supports de WAGO

Il y a 2 supports à clip pour WAGO 221-415 (WAGO incliné de 15°), un par polarité. Ils sont dérivés du design
« support wago 221 » (repris d'un autre projet du mainteneur) et soudés à `cover_right`. Ils sont empilés à la verticale derrière la dalle bas
droite, entre sa ligne centrale verticale et les puits de droite, entrée des fils vers −x (vers les fiches
d'alimentation des dalles et le contrôleur) : x de 188,2 à 213,6, z de −76,3 à −6,7, 3 entre supports (2026-12-11 ;
avant, côte à côte de x 157 à 226,6 et z −65,5 à −40,1, sous la fiche d'alimentation de cette dalle, qui est sur sa
ligne centrale à x = 160 et dépasse de 20 de son dos). Ils sont enfoncés de 3,35 dans le fond (`WAGO_SINK`,
2026-12-12), pour que le point le plus bas du fond du WAGO soit à fleur de sa face intérieure : ils dépassent de
13,9 au lieu de 17,25, le fond comble les vides de leur base. Leur nombre est `WAGO_N` dans `back_cover.py`. Les WAGO sont dans le modèle (`wago_221-415` du dossier
`models`, composant `hardware`, `place_wagos` dans `hardware.py`) : dos en butée au fond de la poche, base sur le
fond incliné, leviers et entrées des fils vers le haut. Les composants `Support 221-415` restent
cachés dans le design : ce sont les corps outils de la jonction `wago_holders_join`, ne pas les supprimer.

### Haut-parleur

Le haut-parleur 8 Ω 5 W du kit Waveshare (45 × 100 × 21, `docs/hardware/waveshare-esp32-s3-rgb-matrix/specs.md`) se
loge dans `cover_right` (décision du 2026-12-11, pour ne réimprimer que cette pièce), à la verticale, derrière le
panneau du bas à droite, membranes vers le mur, à travers une fenêtre du fond (`speaker_mount` dans `back_cover.py`,
`SPEAKER_PARAMS`, `spk_*`). Son contour vient du modèle GrabCAD ; les encoches, les oreilles et leur entraxe, de
l'épreuve essayée avec la pièce reçue (2026-12-12).

| Élément | Cotes | Paramètres |
| --- | --- | --- |
| Position | centre x = 128,4 (4,2 des puits de gauche et des supports du milieu), z = −23 (2,7 au-dessus de la colonne du cadre à x = 130) | `spk_x`, `spk_z` |
| Fenêtre | traversante, forme de la face des membranes (45 × 100 + 0,3 par côté) avec une encoche carrée à chaque coin, sous l'oreille : côtés tangents à la colonne, coin intérieur arrondi sur elle ; bords droits de 27,5 aux bouts et 82,5 sur les côtés ; la face des membranes est au ras du dos et sert de grille | `spk_w`, `spk_l`, `spk_clr`, `spk_out` |
| Colonnes | 4, Ø 8,5 × 5,5 sous les oreilles (36 × 91 ; oreilles à 9,5 sous la face des membranes) | `spk_col_d`, `spk_ear_x`, `spk_ear_z`, `spk_ear_drop` |
| Vis | 4 FHC M4 × 20 côté mur (trous Ø 4,5, fraisures Ø 9, qui entament le bord de la fenêtre de 0,25), écrou M4 sur chaque oreille (environ 2 d'épaisseur), sans rondelle : l'écrou (7 sur plats) couvre le trou de l'oreille (environ 6,5) | `spk_screw_d`, `spk_csk_d` |

- Les fiches HUB75 des panneaux dépassent de **8 mm** de leur dos (`docs/hardware/panel-p2.5-64x32/specs.md`) ; la
  fiche d'entrée du panneau du bas à droite (environ x 115 à 124, z −55 à −31) est sous le haut-parleur, dont
  l'arrière s'arrête à y = 27 : **1,7 mm dans la hauteur mesurée de la fiche**, accepté par le mainteneur, à essayer
  (la fiche et sa nappe devraient céder). Aucune autre place du fond n'évite les fiches (elles se répètent dans
  chaque colonne de panneaux, à 54 mm l'une de l'autre en z) ; `spk_out` = 3 les dégagerait, avec le haut-parleur
  3 mm en saillie du dos et au moins 6 mm d'écart au mur.
- Versions précédentes : poche de 2 mm et 2 grilles de fentes (v30 en M3, v31 et v32 en M4), encoches R 10 et
  colonnes à 38 × 93 d'après le modèle (v30 à v35) : la première épreuve a montré des encoches trop grandes et des
  colonnes trop écartées de 2 mm sur chaque axe.
- Le modèle est dans le design (`speaker_waveshare_8ohm_5W` du dossier `models`, composant `hardware`,
  `place_speaker` dans `hardware.py`), avec ses vis et ses écrous (groupes `speaker_screws` et `speaker_nuts` de
  `hardware.py`, écrous dans l'axe des vis, modèle d'écrou de `fastener_models.py`). Le modèle diffère de la pièce
  reçue (oreilles à 38 × 93, encoches R 10) : il touche les colonnes, les vis et les écrous de quelques mm³, rien
  d'autre.
- Épreuve `speaker_coupon.py` de « megazillo-test-coupons » (`print/fit-coupons/speaker_coupon.3mf`) : mêmes
  encoches et colonnes dans une poche de 2 mm à grilles ; essayée avec le haut-parleur le 2026-12-12, il rentre.

### Pieds muraux

6 pieds imprimés collés côté mur sur le fond (décision du 2026-12-11), 2 par pièce : au droit des puits de vis des
panneaux les plus à l'extérieur (x = ±223,3, z = ±72,3 : 2 sur `cover_left`, 2 sur `cover_right`) et des 2 supports
extérieurs de `cover_middle` (x = 0, z = ±72,5, Ø 9,8 percés à Ø 6,6) : ils écartent le boîtier du mur, ce
qui laisse de l'air derrière le haut-parleur, et portent des patins adhésifs facultatifs. Pièces à part, rien à
réimprimer sur le fond (`wall_feet.py`, composant `wall_feet`, paramètres `foot_*`).

| Élément | Cotes | Paramètres |
| --- | --- | --- |
| Cône | Ø 24 sur le fond (2,6 de la fraisure de la vis d'angle du fond), Ø 16 côté mur, 6 de haut | `foot_base_d`, `foot_top_d`, `foot_h` |
| Puits | Ø 7, droit, au droit du puits de la vis du panneau (Ø 6,5) : la clé et la tête CHC M3 passent | `foot_hole_d` |
| Creux du patin | Ø 12,4 × 2, pour les patins silicone InLine 12 × 3,6 (ils dépassent de 1,6) : écart au mur 6 sans patin, 7,6 avec | `foot_pad_d`, `foot_pad_p` |

- Un patin plein couvre le puits : le percer au centre (emporte-pièce de 6 ou 7) ou le décoller pour sortir la vis du
  panneau.
- Les vis murales des trous de serrure doivent sortir du mur de la hauteur des pieds (et des patins).
- Imprimés base large sur le plateau, sans support (`print/enclosure/wall_feet.3mf`, 6 pieds et les aides au collage : 18 g, 40 min).

### Trous de serrure

Voir § 8.

## 6. Flancs

L'interface de flanc vient du Claudemètre : feuillure, fenêtre, piliers, 4 inserts. Elle est identique des deux
côtés, et toute plaque partant de la plaque générique s'y monte.

| Élément | Cotes | Paramètres |
| --- | --- | --- |
| Plaque générique `side_plate` (flanc gauche) | 144 × 32 × 4 : 3 dans la feuillure, 1 en saillie ; coins R 3, congé de 0,5 sur la face vue ; jeu 0,15 par côté | `plate_h`, `plate_w`, `plate_t`, `plate_proud`, `plate_r`, `plate_rf`, `plate_fit` |
| Position | centrée sur la partie plate du flanc : y de 10,5 à 42,5 | `side_y` = 26,5 |
| Vis | 4 CHC M3 × 6 dans des lamages Ø 6 × 2, à 4 des bords | `cb_d`, `cb_p`, `plate_screw_m` |
| Plaque `side_plate_lp16` (flanc droit) | même plaque, avec au milieu le bossage compact du Claudemètre (86 de long) ; face inclinée de 33 à 30°, crête à 17,5 du flanc | `boss_len`, `boss_face`, `boss_angle`, `boss_sail` |
| Ailettes de la plaque générique | 19 fentes de 26 × 3, 1,5 de profondeur (il reste 2,5), pas de 6, centrées entre les vis ; sur les plaques LP-16, les mêmes fentes là où la face est plate (`fins` de `side_plate_fuse.py`) : 6 sur la plaque à fusible centrée (de ±42 à ±54 du centre), 7 sur la basse (de −54 à −18), 10 sur la plaque sans fusible (−54 à −42 et 18 à 54, repère de la plaque) | `fin_l`, `fin_w`, `fin_d`, `fin_pitch`, `fin_n` |
| Embase LP-16 | alésage Ø 16,5 ; 4 vis à 20 d'entraxe sur inserts M3 de 5 de profondeur ; **connecteur vers le bas** (180°), retournable vers le haut avec la même pièce | `lp16_hole`, `lp16_screws`, `insert_p_min`, `lp16_turn` |

Le modèle porte une LP-16 **2 pôles** : la 4 pôles prévue a le même extérieur. Ses vis sont fournies avec l'embase
(FHC cruciformes, les 4 écrous ne servent pas), les mêmes que sur le Claudemètre : elles vont dans des inserts à
chaud M3, comme dans les plaques du Claudemètre, **vérifié par l'utilisateur** (2026-12-09). La fiche de l'embase est dans le wiki
(« CNLinko LP-16 »).

Contrôle (`check_side_plates.py`, dans les deux sens de l'embase) : le seul recouvrement est l'anneau attendu des
inserts. L'embase reste à 4,6 du cadre, et la pointe des vis à 0,8.

### Plaque à fusible `side_plate_lp16_fuse`

Reprise de la plaque à fusible du Claudemètre (`plaque_bossage_fusible`, forme « Gorge ») : l'embase LP-16 et un
porte-fusible de panneau 5 × 20 (`docs/fr/hardware/fuse-holder-5x20/specs.md`) sur deux faces en marche, axes
parallèles à 45°. **Un seul fusible protège l'arrivée des deux paires** (décision du 2026-12-11). Il ne protège pas
les broches d'une paire si l'autre lâche : la paire restante porte alors tout le courant. `side_plate_lp16`, sans
fusible, reste dans le modèle, masquée, pour un montage sans fusible : toutes se posent sur la même interface.

Deux variantes de la même forme, un composant chacune, qui ne diffèrent que par la place de la forme le long de la
plaque : `side_plate_lp16_fuse`, centrée, et `side_plate_lp16_fuse_low` (2026-12-18), descendue de 26 vers le bord du
bas (connecteur vers le bas), au plus près que permettent les vis d'interface. La basse est montrée sur le flanc
droit, la centrée est gardée, masquée.

Script `side_plate_fuse.py` (`build`, `check`, `fins`, qui prennent le nom de la variante). Les cotes de forme sont en tête du script, pas dans les paramètres du
design : pour en changer, supprimer le composant et le reconstruire. Contour, rails, vis d'interface, alésage et
inserts de la LP-16 viennent des paramètres des autres plaques. La plaque est tournée par `lp16_turn` comme
`side_plate_lp16` : connecteur vers le bas, fusible au-dessus, capuchon lui aussi vers le bas.

| Élément | Cotes |
| --- | --- |
| Face de la LP-16 | 34 de long, 45° ; pied haut à 38 du centre de la plaque (34,4 sur le Claudemètre : forme centrée sur la plaque longue), à 64 sur la variante basse (1 entre le pied et les lamages des vis d'interface) ; LP-16 à 18 du pied |
| Face du fusible | 20 sous celle de la LP-16 ; axe à 8,5 après la marche, 1 entre la collerette et le bossage |
| Tube | section en goutte, flancs tangents aux coins du bossage, Ø 22, nez R 8 ; coins du bossage R 4,5, arêtes R 0,5 ; arasé à la face d'appui |
| Gorge | Ø 20 autour du capuchon, arrêtée à 2,5 sous la face de la LP-16 |
| Creux | largeur de la fenêtre ; parois de 6 sous la face de la LP-16, 4,5 sous la marche |
| Intérieur du tube | paroi de 4, perçage Ø 11,5, empreinte hexagonale de 15,3 sur plats × 3,5 qui bloque l'écrou (on visse par l'extérieur), alésage Ø 18 |

La plaque dépasse de 24,8 du flanc. Contrôle (`check`, connecteur vers le bas) : seuls restent les recouvrements
attendus, les 4 inserts de la plaque dans leurs logements (81,8 mm³, comme les 4 du flanc du cadre). Rien ne touche
les dalles, le contrôleur, le fond ni la visserie. Écarts au cadre : LP-16 5,5 (4,35 sur la variante basse),
porte-fusible 9,5, vis de la LP-16 3,1. À confirmer sur une pièce imprimée, comme sur le Claudemètre : filet (Ø 11 sur le modèle, ou M12), écrou et
tenue du tube.

## 7. Contrôleur et câblage

- Le contrôleur Waveshare ESP32-S3-RGB-Matrix est enfiché sur l'entrée HUB75 de la dalle haut droite. Il est posé
  d'après le gros plan de l'utilisateur (±1 mm), son bord bas au niveau de la rangée d'inserts du bas. Il cache
  l'insert du milieu du bas (`docs/fr/hardware/panel-p2.5-64x32/specs.md`) ; l'insert du coin, qui sert, reste libre.
  Son modèle d'encombrement vient de `controller_model.py`.
- Alimentation : l'embase LP-16 4 pôles reçoit 2 paires +5 V / GND, réunies par un Y, puis par un
  seul fusible, sur la plaque de flanc (§ 6). La distribution se fait en étoile, par un WAGO 221-415 par polarité, avec 5 fils sur chacun :
  - l'arrivée (le Y de la LP-16, après le fusible) ;
  - les 3 câbles en Y fournis avec les dalles, chacun pour 2 dalles ;
  - le contrôleur, par ses écrous H2 / H3.

  Les fils de l'embase passent par la fenêtre du flanc droit.
- Les câbles ne sont pas modélisés. La profondeur prévoit 20 mm pour eux derrière le contrôleur. Ils doivent rester
  hors du chemin des têtes de vis murales (§ 8).

## 8. Fixation murale

### Trous de serrure

Il y a 2 trous de serrure dans `cover_left` et `cover_right` (`keyholes` dans `back_cover.py`). Ce sont des
coupes droites à travers le fond, imprimables sans support.

| Élément | Cotes | Paramètres |
| --- | --- | --- |
| Vis murale | tête Ø 8, tige Ø 4 sous la tête : valeurs de conception à mesurer sur les vis choisies | `keyhole_head_d`, `keyhole_shank_d` (favoris) |
| Position | x = ±180 (360 d'entraxe, entre les connecteurs des dalles du haut) ; haut de la fente à z = 60, au-dessus du centre de gravité | `keyhole_x`, `keyhole_z` |
| Grand trou et fente | Ø 8,6 centré à z = 49,7 ; fente de 4,6 de large, 0,3 de jeu par côté | `keyhole_clr` |
| Course | 10,3 : le boîtier descend de 10,3 après l'engagement des têtes, et chaque tête recouvre 2 de fond au-delà du grand trou | `keyhole_travel`, `keyhole_overlap` |

- Le boîtier pend par le fond. Les 12 FHC M3 × 12 du fond transmettent son poids au cadre.
- Le dessous de la tête doit dépasser du mur d'environ 4,4 (fond de 4 + 0,4 de jeu). C'est une valeur **déduite**,
  par la même règle que le Claudemètre (3 + 0,4).
- Le chemin de la tête (14 de large, 15 derrière le fond) ne touche aucune pièce modélisée.

### Patron de perçage

Le patron est le composant `wall_template` du design « megazillo-test-coupons » (`wall_template.py`). Il reprend le
patron du Claudemètre : une plaque de 1 aux dimensions du boîtier, un cadre de 10, une barre de 20 qui porte
2 trous Ø 3, et des encoches de 1,2 × 3 au milieu des quatre côtés. Ses cotes sont lues dans « megazillo » à
chaque exécution (paramètres `tpl_*`).

- Le contour est celui du boîtier **une fois accroché** : chaque trou est sur l'axe d'une vis quand la tige est en
  butée en haut de la fente.
  - Trous à x = ±180 et z = +60,3 du centre.
  - Soit 30,7 sous le haut du boîtier et 71 des bords latéraux.
- Pour accrocher le boîtier, le présenter 10,6 plus haut (`tpl_drop`), les têtes dans les grands trous, puis le
  laisser descendre.
- Le patron fait 502 × 182, trop grand pour le plateau. Il est donc coupé en 3 morceaux (171 / 160 / 171) à
  x = ±80, emboîtés par des queues d'aronde de 4 / 7 × 5 (jeu 0,15) sur les rails et la barre. Un montant
  borde chaque coupe.
- Les fichiers d'impression sont `print/fit-coupons/wall_template_{left,middle,right}.3mf`.

## 9. Visserie et achats

| Article | Nombre | Où |
| --- | --- | --- |
| Insert à chaud M3 Hangtife HLTI-M3-SET01 (M3 × 5 × 4) | 24 | 12 colonnes du fond, 8 flancs, 4 plaque LP-16 |
| FHC M3 × 12 | 12 | fond → colonnes du cadre (le stock en compte exactement 12) |
| CHC M3 × 12 | 24 | puits du fond → inserts des dalles |
| CHC M3 × 6 | 8 | plaques de flanc |
| Vis de l'embase LP-16 | 4 | fournies avec l'embase (FHC M3 cruciformes), dans 4 inserts de la plaque |
| Porte-fusible de panneau 5 × 20 et fusible | 1 | plaque à fusible (`docs/fr/hardware/fuse-holder-5x20/specs.md`), calibre à choisir |
| WAGO 221-415 | 2 | supports de `cover_right`, un par polarité |
| Acrylique fumé PLEXIGLAS GS Grey 7C83 (21 %), 3 mm | 1 | 488 × 168, à commander aux cotes finales |
| Vis à bois et chevilles | 2 | mur (tête Ø 8, tige Ø 4 sous la tête, à choisir et mesurer) |

Règle de perçage des inserts (fiche `docs/fr/hardware/insert-m3-hangtife/specs.md`) : Ø 4,3, au moins 5 de profondeur,
1,6 de paroi au moins. Tous les logements la respectent ; ils ont été vérifiés par sondes. Les inserts, vis et
écrous sont modélisés dans le composant `hardware` (`hardware.py`), posés par liaisons sur leurs perçages.

## 10. Pièces imprimées

Tout est en PETG. Couleurs du modèle : cadre et plaque LP-16 kaki, fond, plaque gauche, clés et barrettes noirs.

| Pièce | Nombre | Fichier d'impression |
| --- | --- | --- |
| Côtés du cadre | 2 | `print/enclosure/frame_left.3mf`, `frame_right.3mf` (2 × 87 g, 2 × 3 h 40) |
| Barres du cadre, clés, plaque gauche | 2 + 4 + 1 | `print/enclosure/frame_bars.3mf` (74 g kaki + 18 g noir, 3 h 28) |
| Fond, 3 pièces | 3 | `print/enclosure/cover_left.3mf`, `cover_middle.3mf`, `cover_right.3mf` (89 g, 86 g, 84 g ; 3 h 05, 3 h 00, 3 h 10), sans aérations pour l'instant |
| Plaque LP-16, avec fusible (`side_plate_lp16_fuse`, centrée, ou `side_plate_lp16_fuse_low`) ou sans (`side_plate_lp16`) | 1 | `print/enclosure/side_plate_lp16_fuse.3mf` ou `side_plate_lp16_fuse_low.3mf` (21 g, 56 et 57 min) ; sans fusible : exportée, pas encore de 3MF |
| Barrettes de liaison | 10 + 2 de rechange | `print/fit-coupons/links_final.3mf` (8,8 g, 29 min) |
| Patron de perçage | 3 | `print/fit-coupons/wall_template_*.3mf` (3 × 12 g, 3 × 23 min) |

Les volumes donnés aux § 3 et § 5 sont ceux des solides pleins. Le poids imprimé dépend du remplissage : il sera
donné au tranchage (Snorca, couches de 0,20 mm, remplissage 15 %). Les pièces du cadre s'impriment façade sur le
plateau, comme l'épreuve des cannelures : cannelures, lèvre, rainure de l'acrylique (surplomb de 4,4 mm) et
languettes sans support. Les seuls supports imposés sont des supports arborescents à l'extérieur de chaque côté,
sous le haut de la feuillure de la plaque (pont de 138 mm) et de la fenêtre de flanc (126 mm) ; aucun dans la
rainure de l'acrylique. La plaque gauche s'imprime face intérieure sur le plateau, les clés à plat. Le fond
s'imprime face extérieure sur le plateau, sans support (seuls surplombs : l'anneau de 1,5 mm au fond des puits
et les supports de WAGO, à moins de 45°). La plaque à fusible s'imprime face d'appui sur le plateau, avec des supports
arborescents seulement dans le creux derrière la LP-16 (retirés par le dos) et un bloqueur de supports dans l'alésage
du fusible, dont les parois à 45° s'impriment seules.

## 11. Montage (ordre prévu, pas encore essayé)

1. Poser les inserts à chaud : colonnes du cadre, flancs, plaque LP-16.
2. Poser à plat, façade en bas, les deux côtés du cadre et les barres. Glisser l'acrylique dans la rainure, puis
   engager les languettes des barres et glisser les 4 clés par l'arrière.
3. Poser les dalles dans le logement, LED contre l'acrylique, la rangée du bas retournée. Emmancher les
   10 barrettes dans les bossages vides.
4. Enficher le contrôleur sur la dalle haut droite. Câbler l'alimentation : LP-16, WAGO dans leurs supports,
   dalles.
5. Poser chaque pièce du fond, puis la visser aux dalles (8 CHC M3 × 12 par pièce, dans les puits) et au cadre
   (4 FHC M3 × 12).
6. Visser les plaques de flanc (4 CHC M3 × 6 chacune).
7. Mur : marquer avec le patron, percer, poser les vis à 4,4 de saillie environ, puis accrocher (§ 8).

L'accès au contrôleur demande de décrocher le boîtier ; en temps normal, la mise à jour passe par OTA.

## 12. Contrôles faits sur le modèle

- Interférences entre toutes les pièces. Seuls restent les recouvrements attendus : les inserts dans leurs
  logements (Ø 5 dans Ø 4,3), l'anneau des inserts de la LP-16, et les écarts du modèle Adafruit (§ 4).
- Aucune fonction en erreur dans la chronologie.
- Logements d'inserts : fond fermé ou épaulement, parois d'au moins 1,6 (24 logements sondés).
- Plaques de flanc dans les deux sens de l'embase (`check_side_plates.py`) ; plaques à fusible, centrée et basse,
  connecteur vers le bas (`side_plate_fuse.py`, `check`).
- Chemin des têtes de vis murales libre.
- Cannelures et ailettes (`relief.py`, `probe`) : profondeurs sondées aux cannelures, aux méplats, aux coupes et
  au-delà de `flute_x_max` ; `flute_d`, `flute_pitch` et `fin_n` changés puis remis, le modèle suit.

## 13. Fichiers de conception

| Script (`design/fusion/scripts/`) | Rôle |
| --- | --- |
| `lib.py` | fonctions communes (paramètres, esquisses, extrusions, couleurs), reprises du Claudemètre |
| `frame.py` | cadre d'un seul tenant : boîte, fenêtre, rainure, logement, cavité, interface de flanc |
| `frame_split.py` | coupe du cadre en 4 pièces, languettes, clés, rainures en V ; export STL de l'assemblage, export 3MF (écrit par Fusion) des pièces à imprimer (`export_print`) |
| `side_plates.py`, `check_side_plates.py` | plaques de flanc, embase LP-16, contrôle |
| `side_plate_fuse.py` | plaque LP-16 avec porte-fusible (reprise du Claudemètre), contrôle |
| `front_stack.py` | acrylique, dalles (modèle Adafruit 5036), contrôleur |
| `controller_model.py` | modèle d'encombrement du contrôleur Waveshare |
| `back_cover.py` | fond : colonnes du cadre, pièces, vis, puits, appuis, supports de WAGO, trous de serrure, monture du haut-parleur |
| `panel_links.py` | barrettes de liaison entre dalles |
| `hardware.py` | inserts et vis, posés par liaisons ; WAGO posés dans leurs supports, haut-parleur dans sa monture |
| `relief.py` | relief : cannelures du cadre, ailettes de la plaque de flanc générique ; sonde de profondeur |
| `fit_coupons.py` | épreuves (emmanchement, entraxe, barrettes définitives) et export STL d'un composant |
| `flute_coupon.py` | épreuve des cannelures : tranche cannelée du cadre autour d'une coupe, copiée de « megazillo », clés 1 à 6 |
| `speaker_coupon.py` | épreuve de la monture du haut-parleur : plaque de l'épaisseur du fond avec la fenêtre, les colonnes et les trous fraisés de la monture |
| `wall_feet.py` | les 6 pieds muraux collés sur le fond (cônes percés au droit des puits de vis des panneaux les plus à l'extérieur et des supports extérieurs de la pièce du milieu, creux de patin) |
| `wall_template.py` | patron de perçage du mur |
| `export_mockup_parts.py` | export des pièces visibles (maillages, positions, couleurs) vers `design/blender/fusion_export/`, source de la maquette Blender et de la page 3D |

- Chaque script se lance dans Fusion par le MCP ; la ligne d'appel est en tête de fichier.
- Les cotes sont des paramètres utilisateur. Paramètres favoris : `border`, `panel_screw_l`, `panel_screw_e`,
  `boss_pin_l`, `link_pitch`, `link_pin_fit`, `key_fit`, `keyhole_head_d`, `keyhole_shank_d`, `flute_*`, `fin_*`.
- Régénérer les fichiers d'impression : voir `print/README.fr.md`.
- `design/fusion/megazillo.f3z` : archive du design (version 39) avec ses modèles externes, à ouvrir dans Fusion
  (Fichier > Ouvrir, depuis l'ordinateur ; Fusion envoie le design et ses modèles dans le dossier choisi). Pour la
  refaire : Fichier > Exporter, type `.f3z`, à la main (l'export par l'API laisse les modèles externes de côté).
  Fusion écrit dans l'archive des chemins locaux, avec le nom d'utilisateur Windows : `clean_f3z.py` les retire avant
  la publication (skill `update-fusion-archive`).
- Maquette Blender et page 3D : après chaque version du design, `export_mockup_parts.py`, puis
  `build_enclosure_d.py` dans Blender et `export_mockup.py` (skill `update-mockup`, `design/mockup/README.fr.md`).

## 14. Reste à faire

- Imprimer l'épreuve des cannelures (`print/fit-coupons/flute_coupon.3mf`) : lèvre de façade, cannelures sur
  l'arrondi, coupe cachée, ajustement des clés 1 à 6 ; puis régler `flute_*` et `key_fit`.
- Aérations : jusqu'à environ 40 W dans le boîtier, ventilation à valider.
- Fixation du contrôleur, passage et maintien des câbles. Fusible : calibre à choisir ; filet (Ø 11 ou M12) et
  calibre du porte-fusible à confirmer sur la pièce achetée.
- Vis murales à choisir et mesurer.
- Les 3MF du fond, à refaire une fois les aérations ajoutées.
- Impression du tronçon du milieu avec 2 dalles pour l'essai, puis de l'ensemble ; commande de l'acrylique.
