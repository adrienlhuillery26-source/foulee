# Deuxième tour, étape 3 : le design system

Le premier tour avait posé les couleurs des quatre ambiances. Celui-ci finit le reste : textes, arrondis, couleurs isolées, composants. Les valeurs sont dans `jetons.json`, l'image des composants dans `captures/composants.webp`.

## Ce qui change

| | Avant | Après |
| --- | --- | --- |
| Tailles de texte écrites en dur | 71 valeurs | 10 jetons, plus les titres fluides et quelques exceptions listées plus bas |
| Tailles visibles sur la page Rang | 13 | 9 |
| Arrondis | 34 valeurs | 6 jetons, plus les ronds et les petites barres |
| Couleurs isolées dans les règles | 132 | 97, surtout des dessins : coureur, muscles, parcours |
| Bord des champs | trop pâle | au moins 3,7 pour 1 |
| Commandes repliées sans flèche | 2 | 0 |

## Textes

| Jeton | Taille | Usage |
| --- | --- | --- |
| `--f0` | 11 | barre d'onglets, repères de calendrier |
| `--f1` | 12 | surtitre, badge |
| `--f2` | 13 | aide, légende |
| `--f3` | 14 | bouton, tableau |
| `--f4` | 16 | texte courant, champ |
| `--fs` | 18 | titre de carte |
| `--f5` | 20 | titre de bloc |
| `--f6` | 26 | titre de section |
| `--fl`, `--f7`, `--fx` | 32, fluide, 46 | grands chiffres, titre d'écran |

Exceptions voulues : logo et bandeau de rang (dessinés au pixel), ouverture, textes des dessins SVG, titres de Couloir (lettre étroite, donc plus grande).

## Arrondis

`--r-1` 6, `--r-2` 10, `--r-3` 14, `--r-4` 18, `--r-5` 24, `--r-pill`. Les cartes et boutons gardent `--r-card` et `--r-ctl`, propres à chaque ambiance.

## Couleurs par rôle

Or en cinq tons (`--or-1` à `--or-5`), hausse et baisse (`--haut`, `--bas`), série (`--feu`), repère (`--repere`), texte sur fond vif (`--encre`), bord de champ (`--bord`).

## Composants

| Composant | États | Règles |
| --- | --- | --- |
| Bouton principal | repos, pressé, focus, indisponible | un seul par bloc, 44 px de haut au moins |
| Bouton secondaire | mêmes états | contour, jamais plus voyant que le principal |
| **Comme prévu** | repos, pressé, focus | « Noter une séance », sur la première ligne. Remplit type et durée **seulement quand on appuie**. Absent sans séance prévue. L'effort et la douleur restent à saisir. Construit à l'étape 4 |
| Repli | fermé, ouvert | toujours une flèche, retournée en 240 ms, immobile en mouvement réduit |
| Champ | vide, focus, erreur | vide à l'ouverture, texte de 16 px pour éviter le zoom de l'iPhone |
| Carte | repos | relief propre à l'ambiance |
| Alerte | repos | un problème, sa raison, une action |

## Contrôles

- Contrastes calculés sur 15 paires par variante, 105 en tout : aucun échec. Texte le plus juste 4,51 (bouton violet et bleu de Foulée).
- Navigation 340/340, interactions 38/38, ambiances 93/93, génération et ouvertures 13/13, ouverture 5/5, hors ligne vérifié avec Couloir.
- Accessibilité automatique : aucun défaut sur Couloir et Relief.
- Zones à toucher : 323 commandes sondées à 390 px, toutes à 44 px environ. Le relevé de l'étape 1 mesurait la taille dessinée, pas la zone réelle, plus large.
- Poids compressé : 442 157 octets, contre 441 813.

## Figma

Fichier « Foulée : bibliothèque et écrans » : collection « Socle », trois variables de plus par ambiance, styles de texte alignés sur l'application, quatre familles de composants (champ, repli, « Comme prévu », alerte) et une planche dans les sept variantes.
