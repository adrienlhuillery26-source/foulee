# Étape 3 : un socle commun, quatre ambiances

Choix retenu : ne pas trancher entre les directions, mais les offrir toutes sur la même application, avec l'ambiance d'origine.

## Principe

Une seule structure, un seul jeu de composants, les mêmes données. Trois attributs sur la page changent le décor :

| Attribut | Valeurs | Rôle |
| --- | --- | --- |
| `data-amb` | absent (Foulée), `frontale`, `couloir`, `relief` | lettre, forme des cartes, paysage |
| `data-lum` | `clair`, `sombre` | lisibilité, ombres |
| `data-pal` | jeu de couleurs | toutes les couleurs, aussi pour les objets 3D |

Réglages > Ambiance : quatre vignettes, puis Auto, Clair ou Sombre. Foulée reste de nuit et garde ses cinq palettes ; c'est l'ambiance par défaut, donc rien ne change tant qu'on ne choisit pas. Le choix est propre à l'appareil et n'est pas ajouté aux données d'entraînement.

## Ce que chaque ambiance change

| | Foulée | Frontale | Couloir | Relief |
| --- | --- | --- | --- | --- |
| Paysage 3D | crépuscule | nuit de lune, faisceau de lampe | stade et piste | terrain en strates, sentier balisé |
| Titres | lettres en épaisseur | Familjen Grotesk | Sofia Sans Condensed | Instrument Sans |
| Cartes | verre néon | dalles bleu nuit, sans lueur | dossard épinglé, angles nets | pile de courbes de niveau |
| Action principale | violet et bleu | ambre | jaune | vert |

Couleurs : `ambiances.json`. Images : `ambiances/`.

## Composants : règles communes

- Bouton principal : `--btn` et `--on`. Secondaire : surface `--surf`. États pressé et focus inchangés.
- Onglets, sélection : 22 % de `--cool` sur la surface, texte `--ink`.
- Texte : `--ink`, secondaire `--mut`, lien `--hi`. En clair, l'or et le vert vif deviennent bruns et vert profond.
- Bandeau de rang : plaque sombre et dorée dans tous les décors.

## Contrôles

- Contraste : environ 1 285 textes par variante, 12 écrans, calculés contre le pire point de chaque fond.
- 93 vérifications de bascule : clair et sombre, suivi du téléphone, retour à Foulée, données identiques, aucun débordement à 320 et 390 points.
- Non-régression : navigation 340/340, interactions 38/38, 3D 28/28, petites pièces 18/18, coureur 14/14, ouverture 5/5, transitions 33/34 (échec déjà connu avant ce travail).
- Hors ligne : ouverture vérifiée avec une ambiance choisie.
- Poids : voir l'étape 6.

## Figma

Bibliothèque « Foulée : bibliothèque et écrans » : 98 variables de couleur (14 par variante), 8 styles de texte, 3 familles de composants (logo, bouton, barre d'onglets) et l'accueil dans les sept variantes. Une collection par variante, car l'offre gratuite ne garantit pas plusieurs modes.
