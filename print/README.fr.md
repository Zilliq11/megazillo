# Impression

[English](README.md) | **Français**

Fichiers prêts à imprimer sur la Snapmaker U1 (Snorca), et leurs générateurs. Aucun 3MF n'embarque de profil de
filament ni de `project_settings.config` : imprimante, process et filaments sont ceux choisis dans Snorca. Ouvrir par
**Fichier → Ouvrir un projet**.

| Dossier / fichier | Contenu |
|---|---|
| `fit-coupons/links_final.3mf`, `links_final.recipe.json` | 12 barrettes de liaison définitives (entraxe 15, tétons Ø 7,2 en force ; 10 + 2 de rechange), PETG noir (tête 3) : 8,8 g, 29 min |
| `fit-coupons/wall_template_left.3mf`, `_middle`, `_right` (+ recettes) | patron de perçage du mur en 3 morceaux à queues d'aronde : contour du boîtier accroché, trous Ø 3 sur l'axe des vis (x ±180, z 60,3), 1 mm, PETG noir (tête 3) : 3 × 12 g, 3 × 23 min |
| `fit-coupons/flute_coupon.3mf`, `flute_coupon.recipe.json` | épreuve des cannelures : tranche de 39 mm de la bordure haute autour de la coupe x = −80 (frame_left, frame_top), copiée avec ses cannelures (4 × 0,9 au pas de 16, 3 sur l'épreuve) jusqu'à la fenêtre ; lèvre de façade, cannelures sur l'arrondi R5, coupe cachée dans une cannelure. 6 clés numérotées de 1 à 6, jeu par côté 0,20 / 0,15 / 0,10 / 0,05 / 0 / −0,05 mm, pour choisir `key_fit` (légèrement en force). Pièces du cadre façade sur le plateau avec une bordure de 5 mm, PETG kaki (tête 2) ; clés à plat, PETG noir (tête 3) : 13,1 g, 1 h 08 |
| `fit-coupons/speaker_coupon.3mf`, `speaker_coupon.recipe.json` | épreuve de la monture du haut-parleur : plaque 55 × 110 × 4 comme le fond, avec la monture prévue dans `cover_right` pour le haut-parleur 8 Ω 5 W du kit Waveshare : poche de 2 mm à la forme de la face des membranes (+0,3 par côté) avec une encoche carrée à chaque coin, tangente à la colonne et arrondie sur elle, 2 grilles de fentes, 4 colonnes Ø 8,5 × 7,5 sous les oreilles (36 × 91), vis FHC M4 × 20 fraisées côté mur (trous Ø 4,5, fraisures Ø 9), écrou M4 sur l'oreille ; essayée le 2026-12-12, le haut-parleur rentre (le fond a les mêmes encoches et colonnes, en fenêtre traversante). Côté mur sur le plateau, colonnes en haut, sans support, PETG noir (tête 3) : 14,6 g, 37 min |
| `enclosure/frame_left.3mf`, `frame_right.3mf` (+ recettes) | côtés du cadre (en C, 155 × 182 × 48, coupes à x = ±96), design Fusion « megazillo » v25, façade sur le plateau avec une bordure de 5 mm, PETG kaki (tête 2) ; supports arborescents imposés seulement à l'extérieur du flanc, sous la feuillure de la plaque et la fenêtre de flanc : 100 % de remplissage dans un cylindre de 10,3 autour de chaque insert M3 (colonnes du fond, plaque de flanc) : 2 × 87 g, 2 × 3 h 40 |
| `enclosure/frame_{left,right,bars}_front_up.3mf` (+ recettes) | variante des trois fichiers du cadre **façade en haut** (chant arrière des parois sur le plateau, bordure de 5 mm), supports normaux automatiques (rebord de la bande avant, feuillure et fenêtre de flanc, poches des clés), mêmes modificateurs d'inserts : côtés 2 × 111 g, 2 × 3 h 56 ; barres, clés et plaque 97 g + 20 g, 4 h 14 (avant le 2026-12-18, en supports arborescents : 2 × 109 g mais 2 × 5 h 45 ; 94 g + 19 g, 5 h 35) |
| `enclosure/frame_bars.3mf`, `frame_bars.recipe.json` | barres haute et basse du cadre (199,7 × 15,3 × 48), façade sur le plateau avec une bordure de 5 mm, PETG kaki (tête 2) ; 4 clés en queue d'aronde (`key_fit` −0,05) et plaque de flanc gauche (ailettes, face intérieure en bas), PETG noir (tête 3) ; sans support ; 100 % de remplissage autour des inserts des colonnes : 74 g + 18 g, 3 h 28 |
| `enclosure/cover_left.3mf`, `cover_middle.3mf`, `cover_right.3mf` (+ recettes) | pièces du fond (2 dalles chacune ; trous de serrure sur la gauche et la droite, supports de WAGO et monture du haut-parleur sur la droite), face extérieure sur le plateau, PETG noir (tête 2 pour la gauche, tête 4 pour les autres), remplissage gyroïde et réglages de ponts du mainteneur, sans support, sans aérations pour l'instant : 89 g, 86 g, 84 g ; 3 h 05, 3 h 00, 3 h 10 |
| `enclosure/wall_feet.3mf`, `wall_feet.recipe.json` | les 6 pieds muraux (2 par pièce du fond), collés côté mur (cône Ø 24 → 16 × 6, puits Ø 7 jusqu'à la vis du panneau, creux Ø 12,4 × 2 pour patins InLine 12 × 3,6), et les aides au collage (2 goupilles de centrage, 1 gabarit). Base large sur le plateau, sans support, PETG noir (tête 3) : 18 g, 40 min |
| `enclosure/side_plate_lp16_fuse.3mf` (+ recette) | plaque de flanc LP-16 avec porte-fusible et 6 ailettes (design v28), face d'appui sur le plateau, PETG kaki (tête 2) ; supports arborescents (auto) seulement dans le creux derrière la LP-16, retirés par le dos ; bloqueur de supports dans l'alésage du fusible (ses parois à 45° s'impriment seules) ; 100 % de remplissage autour des 4 inserts de la LP-16 : 21 g, 56 min |
| `enclosure/side_plate_lp16_fuse_low.3mf` (+ recette) | la même plaque, forme descendue de 26 mm vers le bord du bas (`side_plate_lp16_fuse_low`, design v39), 7 ailettes ; mêmes supports, bloqueur et modificateurs des inserts : 21 g, 57 min |

Les pièces sortent de Fusion en 3MF écrits par Fusion, pas en STL (règle du 2026-12-18), chacune dans le repère de son
composant : les recettes donnent leurs formes et leur pose dans ce repère (pour le boîtier : celui du modèle, sauf les
plaques de flanc, dans le repère de plaque de `side_plates.py`). Les épreuves ci-dessous lisent encore des STL. Les
pièces viennent du dossier d'export de Fusion (`%TEMP%\megazillo\export` sous Windows), donné par `MZ_FUSION_EXPORT`
dans `.env` (modèle : `.env.example`). Charger `.env` avant les commandes ci-dessous :

```bash
set -a; . ./.env; set +a
```

## Régénérer les barrettes et le patron de perçage

Les épreuves d'emmanchement et d'entraxe (`fit_coupons.py`, fonctions `run` et `run_pitch`) sont validées : leurs
fichiers d'impression ne sont plus gardés ici.

Barrettes définitives : dans Fusion (design « megazillo-test-coupons »), `run_final` puis
`export(None, 'link_final', 'links_final')` de `design/fusion/scripts/fit_coupons.py`, puis :

```bash
impression-3d projet print/fit-coupons/links_final.recipe.json --stl-dir "$MZ_FUSION_EXPORT/links_final" -o print/fit-coupons/links_final.3mf
```

Patron de perçage : dans Fusion, `wall_template.py` (`run`, lit les cotes du design « megazillo ») puis
`export(None, 'wall_template', 'wall_template')` de `fit_coupons.py`, puis pour chaque morceau :

```bash
for p in left middle right; do impression-3d projet print/fit-coupons/wall_template_$p.recipe.json --stl-dir "$MZ_FUSION_EXPORT/wall_template" -o print/fit-coupons/wall_template_$p.3mf; done
```

## Régénérer le cadre, les clés, la plaque gauche, le fond, les plaques à fusible et les pieds muraux

Dans Fusion (design « megazillo »), `export_print` de `design/fusion/scripts/frame_split.py` (maillages en haute
qualité dans `export/enclosure`, 3MF écrits par Fusion) ; pour les pieds muraux, `export` de
`design/fusion/scripts/wall_feet.py` (design « megazillo ») et `export_tools` (design « megazillo-test-coupons », aides au
collage), dans `export/wall_feet` ; puis :

```bash
for r in frame_left frame_right frame_bars frame_left_front_up frame_right_front_up frame_bars_front_up cover_left cover_middle cover_right side_plate_lp16_fuse side_plate_lp16_fuse_low; do impression-3d projet print/enclosure/$r.recipe.json --stl-dir "$MZ_FUSION_EXPORT/enclosure" -o print/enclosure/$r.3mf; done
impression-3d projet print/enclosure/wall_feet.recipe.json --stl-dir "$MZ_FUSION_EXPORT/wall_feet" -o print/enclosure/wall_feet.3mf
```

## Régénérer l'épreuve des cannelures

Dans Fusion, « megazillo » actif et « megazillo-test-coupons » ouvert, `run` puis `export` de
`design/fusion/scripts/flute_coupon.py` (la tranche et ses cannelures sont copiées de « megazillo » tel qu'il est ouvert :
le relancer après un changement des paramètres `flute_*`), puis :

```bash
impression-3d projet print/fit-coupons/flute_coupon.recipe.json --stl-dir "$MZ_FUSION_EXPORT/flute_coupon" -o print/fit-coupons/flute_coupon.3mf
```

## Régénérer l'épreuve de la monture du haut-parleur

Dans Fusion, avec « megazillo-test-coupons » ouvert, `run` puis `export` de `design/fusion/scripts/speaker_coupon.py`
(ses cotes sont en tête du script), puis :

```bash
impression-3d projet print/fit-coupons/speaker_coupon.recipe.json --stl-dir "$MZ_FUSION_EXPORT/speaker_coupon" -o print/fit-coupons/speaker_coupon.3mf
```
