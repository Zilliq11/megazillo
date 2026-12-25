[English](README.md) | **Français**

# D'autres boîtiers pour Megazillo

Des idées de boîtiers autour du même écran (6 panneaux HUB75, 480 × 160 mm). Proposées par [Zilliq11](https://github.com/Zilliq11), elles sont indépendantes du boîtier principal, décrit dans `docs/fr/enclosure.md`.

- `concepts/` : six maquettes de style, pas imprimables telles quelles.
- `radio/` : la radio des années 60, découpée en pièces pour un plateau de 250 mm. **Rien n'a encore été imprimé ni monté.**

![Six styles](concepts/preview.png)

## Radio

Page 3D, assemblée ou éclatée : https://zilliq11.github.io/megazillo/ (fichiers dans `radio/page/`, adaptés de `design/mockup/`). Elle est servie par la branche `gh-pages` du fork [Zilliq11/megazillo](https://github.com/Zilliq11/megazillo). Pour l'y mettre à jour : exporter un STL par corps depuis l'outil de CAO, lancer `radio/page/build_glb.py` dans Blender, committer, puis `git subtree push --prefix enclosures/radio/page origin gh-pages`.

![Radio](radio/preview.png)

576 × 300 × 122 mm avec les pieds et les boutons. Les cotes des panneaux, de l'acrylique, du contrôleur et des inserts viennent des documents et de l'export Fusion de ce dépôt.

| Pièce | Morceaux | Matière |
|---|---|---|
| Caisson | 4 (gauche, haut, bas, droite) | PETG crème |
| Porte-panneaux | 2 | PETG foncé |
| Fond | 3 | PETG foncé |
| Grille | 2 | PETG crème |
| Nom « Megazillo » en cursive | 1 | PLA aspect laiton |
| Joues | 2 | PLA aspect bois, ou chêne de 18 mm |
| Pieds | 4 | PLA aspect bois |
| Filet, boutons | 2 + 2 | PLA aspect laiton |

Visserie : 60 inserts à chaud M3 × 5 × 4 ; vis M3 : 8 de 12 mm (jonctions du caisson), 20 de 10 mm (joues, pieds), 56 de 8 mm (panneaux, porte-panneaux, fond, haut-parleur) ; acrylique 488 × 168 × 3 (en option) ; embase LP-16 et porte-fusible 5 × 20 à l'arrière.

Joints décalés : les panneaux se touchent à x = ±80 mm, le caisson est coupé à ±100, les porte-panneaux à 0 et le fond à ±68. Une pièce vissée passe donc d'un seul tenant sur chaque joint des panneaux et du caisson.

L'acrylique fumé est en option : les panneaux sont vissés à leurs porte-panneaux et ne reposent pas dessus. Sans lui, l'écran est bien plus lumineux, mais on voit les LED éteintes et les joints des panneaux, les panneaux sont environ 6 mm en retrait avec un jour de 1 mm autour, et les LED ne sont pas protégées. On peut l'ajouter plus tard en démontant le fond et les porte-panneaux.

Montage : assembler le caisson par l'intérieur, poser l'acrylique (en option) puis les panneaux par l'arrière, visser les porte-panneaux, câbler, fermer. La grille et le filet se collent ; le nom se colle sur la moitié pleine de la grille. Son tracé (`radio/name.svg`) vient de la police [Damion](https://github.com/googlefonts/damionFont) (SIL Open Font License), lettres reliées.

Vérifié en CAO : aucune collision, parois d'au moins 1,6 mm sur le caisson, les porte-panneaux et la grille, et aucun support nécessaire pour les pièces, dans la position donnée. La solidité n'a pas été calculée. À essayer d'abord sur de petites épreuves : trous d'inserts, perçage des boutons (axe en D de 6 mm), filet du porte-fusible, colonnes du haut-parleur.

Pas résolu : les supports des WAGO, et les deux boutons. Le contrôleur n'a que deux broches libres : des encodeurs demandent une carte I²C ou un second ESP.

Fichiers d'impression : `radio/print/` ; les filaments se choisissent dans le slicer. `generate.py` écrit la source CAO (Partdown, pour l'artifact 3D Builds) : `python3 enclosures/radio/generate.py <dossier>`.
