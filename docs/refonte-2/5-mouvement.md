# Deuxième tour, étape 5 : le mouvement

Fil conducteur : la 3D sert à relier un geste à son effet. Rien n'est ajouté pour décorer.

## Ce qui est nouveau

| Geste | Avant | Maintenant | Durée |
| --- | --- | --- | --- |
| Ouvrir une séance | la page glissait, sans lien avec la ligne touchée | la carte se soulève, bascule et devient l'en-tête du rapport ; au retour elle se range dans sa ligne | 480 ms, retour 400 ms |
| Passer de clair à sombre | un simple voile | une roue tourne : le soleil descend, la lune monte, et l'inverse | 820 ms |
| Choisir dans un sélecteur (Lumière, Animations) | la pastille sautait | elle glisse de l'ancien choix au nouveau | 240 ms |
| Premier rapport d'une séance tout juste notée | texte affiché d'un bloc | « En bref » se dessine en points puis s'écrit, une seule fois | 1,5 s |
| Supprimer une ligne, annuler | la ligne disparaissait | elle se replie ; annuler la déplie | 240 ms, 400 ms |
| Champ à corriger | bordure seule | le champ fait non de la tête, en perspective | 400 ms |

Captures : `captures/etape-5-seance.webp`, `etape-5-ambiances.webp`, `etape-5-lumiere-rapport.webp`.

## Harmonisation

Les durées dispersées du changement de page, des listes et des sélecteurs (220 à 520 ms) sont ramenées à cinq valeurs : 240, 320, 400, 480 ms, et 150 ms ou moins pour les retours d'appui. L'ouverture de l'appli et la scène d'arrivée gardent leur propre rythme.

## Défaut trouvé et corrigé

Annuler une suppression faisait croire à un progrès : l'appli relançait la scène d'arrivée et pouvait annoncer une nouvelle division. L'annulation remet maintenant l'état d'avant, sans récompense.

## Choix

- GSAP et React Bits ne sont pas ajoutés : l'appli n'utilise pas React, et tout tient avec les animations du navigateur, sans poids de bibliothèque. Leurs règles (un seul mouvement par geste, transform et opacité) sont suivies.
- Les chiffres à rouleaux et les graphiques 3D animés existaient déjà et n'ont pas été refaits.
- Seuls `transform` et `opacity` bougent. Aucun appui n'est bloqué. « Réduire les animations » coupe tout.

## Vérifications

- Gestes de l'étape, interruptions et mouvement réduit : 27/27.
- Navigation 340/340, interactions 38/38, ambiances 93/93, étape 4 20/20, génération 13/13, ouverture 5/5, bandeau 160/160.
- Accessibilité (axe) : aucun défaut sur Foulée, Couloir et Relief. Défauts visuels : 0 sur 7 réglages, de 320 à 440 px.
- Hors ligne : la page s'ouvre, sans erreur.

Fluidité, processeur ralenti 4 fois et sans carte graphique, une seule mesure par cas (images par seconde) :

| Geste | Sans l'effet | Avec |
| --- | --- | --- |
| Ouvrir une séance | 13 | 15 |
| Revenir | 24 | 20 |
| Supprimer | 42 | 35 |
| Clair ou sombre | 40 | 37 |

L'ouverture d'un rapport était déjà lourde sans l'effet : c'est la construction de la page qui coûte. À alléger à l'étape 6, avec la scène d'arrivée.

## Bannière de niveau redessinée

Retour d'usage : la bannière ne convenait toujours pas. Elle est redessinée, pas retouchée (`captures/banniere-avant-apres.webp`, avant à gauche, après à droite).

- Un seul écusson, celui du rang de vitesse, plus grand et posé en avant de la plaque. L'écusson de constance, illisible à cette taille, reste sur la page Rang et dans la description lue par les lecteurs d'écran.
- La plaque prend la matière de l'ambiance, claire ou sombre. Le métal du rang colore le contour et la tranche.
- Le niveau devient « Niv. 12 » avec une barre d'XP, à la place de l'hexagone et de son arc.
- Deux lignes communes : rang et série, puis niveau et « sem. ».
- La bannière se resserre d'elle-même quand la place manque : 200 cas vérifiés, de 320 à 440 px.
