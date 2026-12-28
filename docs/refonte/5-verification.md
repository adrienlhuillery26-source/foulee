# Étape 7 : vérification

Version contrôlée : celle de ce dépôt, comparée à la version en ligne (`main`), avec des données fictives.

## Parité avec la version en ligne

| Contrôle | Résultat |
| --- | --- |
| Commandes (boutons, champs, liens) sur 13 écrans | 538 avant, aucune perdue. Un libellé change (l'écusson du profil, nommé pour les lecteurs d'écran) |
| Texte des écrans | identique sur 12 écrans ; Réglages gagne le choix d'ambiance |
| Données enregistrées après ouverture | identiques, hors horodatages créés par la démo |
| Ouverture (Foulée), 6 instants comparés | identique au pixel près |
| Logo et icônes | fichiers identiques |
| Hors ligne (Couloir, avec ses polices) | fonctionne, aucune erreur |

## Tests

55 suites passées sur la nouvelle version. Les 33 qui n'étaient pas parfaites ont été rejouées sur la version en ligne : **aucun nouvel échec** dû à la refonte. Une seule différence de chiffres : des débordements relevés sur Programme pendant l'animation d'entrée ; mesurés au repos à 320, 820 et 844 px, il n'y en a aucun dans les deux versions. Ces échecs viennent surtout d'anciens tests écrits pour des écrans qui ont changé depuis ; plusieurs s'arrêtent en route et ne prouvent donc rien, ni avant ni après.

| Domaine | Résultat |
| --- | --- |
| Navigation (25 parcours) | 340 / 340 |
| Interactions | 38 / 38 |
| Douleur | 17 / 17 |
| Import .FIT | 31 / 31 |
| Séances et recalage | 41 / 41 |
| Sauvegarde et restauration | 7 / 7 |
| Ambiances | 93 / 93 |
| Génération et ouvertures | 13 / 13 |
| Coureur | 14 / 14 |
| Mouvement | 33 / 34, écart de durée déjà connu à la deuxième visite d'un écran |

## Bugs trouvés pendant la refonte

| Gravité | Bug | État |
| --- | --- | --- |
| Moyenne | Éléments à toucher cachés aux lecteurs d'écran (légende du programme, écusson du profil) | corrigé, existait en ligne |
| Moyenne | Liste du journal mal annoncée aux lecteurs d'écran | corrigé, existait en ligne |
| Moyenne | Relief : le tracé rouge passait derrière les titres | corrigé |
| Moyenne | Changements d'ambiance rapides : plantage du navigateur de test avec la première technique | corrigé, technique remplacée |
| Faible | Couleur de la barre d'état perdue au redémarrage dans une ambiance | corrigé |
| Faible | Couleurs de graphiques trop proches pour les daltoniens dans quatre variantes | corrigé |

Aucun bug bloquant ou majeur ouvert.

## Accessibilité

- Contrôle automatique axe (WCAG 2.2 A et AA), 13 écrans : 0 défaut dans les quatre ambiances.
- Contraste, environ 1 285 textes par variante : 0 sous le seuil AA dans les sept variantes.
- Non testé : lecteur d'écran réel.

## Vitesse et fluidité

| Mesure (processeur ralenti 4 fois, profil vide, 3 essais) | En ligne | Refonte |
| --- | --- | --- |
| 4G, application utilisable | 2,38 s | 2,40 s |
| 4G lente, application utilisable | 4,68 s | 4,06 s |
| Premier téléchargement compressé | 474 Ko | 441 Ko, puis 365 Ko d'image du coureur à part |

Défilement de l'accueil, du programme et de l'analyse : 60 images par seconde dans les quatre ambiances, sans blocage. Mesure faite sur un navigateur d'ordinateur ralenti, sans carte graphique : **la fluidité des graphiques 3D sur un vrai iPhone reste à confirmer**.

## Passe finale impeccable

- Corrigé : tracé de Relief derrière les titres, défauts pour lecteurs d'écran.
- Conservé volontairement : le détecteur signale 83 motifs (80 avant la refonte), surtout des liserés colorés et des cadres imbriqués. Les liserés portent un sens (type de séance, alerte) et le relief est la marque de l'application.

## Avant et après

Accueil, programme, analyse et rang.

| Version | Capture |
| --- | --- |
| En ligne | ![En ligne](foulee-sombre-av.webp) |
| Foulée | ![Foulée](foulee-sombre-ap.webp) |
| Frontale | ![Frontale](frontale-sombre-ap.webp) |
| Couloir | ![Couloir](couloir-clair-ap.webp) |
| Relief | ![Relief](relief-clair-ap.webp) |

Vidéo : [demo.mp4](demo.mp4)
