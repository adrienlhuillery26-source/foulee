# Deuxième tour, étape 7 : vérification

Version contrôlée : celle de cette branche, comparée à la version en ligne (`main`), avec des données fictives.

![Avant, après, et après en Frontale clair](captures/etape-7-avant-apres.webp)

Première rangée : version en ligne. Deuxième : cette branche, même ambiance. Troisième : cette branche en Frontale clair.

## Parité avec la version en ligne

| Contrôle | Résultat |
| --- | --- |
| Commandes (boutons, champs, liens) sur 14 écrans | 514 avant, aucune perdue |
| Texte et données des écrans | identiques, sauf Réglages qui gagne le choix d'ambiance et de lumière (7 boutons) |
| Mise en page (score de `replica-diff`, couleurs ignorées) | Journal 97, Courses 94, Rang 91, Profil 91, Calendrier 82, Analyse 80, Accueil 76, Programme 75. Les écarts viennent des retours à la ligne et de la bannière, pas d'éléments déplacés |

## Parcours

12 parcours, 89 contrôles : 89 réussis après correction.

Noter une séance (saisie vide, excessive, accents, double appui), retour arrière et rechargement pendant la saisie, deux onglets ouverts, modifier, supprimer et annuler, stockage plein, courses, nuit et forme du jour, première ouverture, clavier seul, et les autres écrans.

## Bugs trouvés

| N° | Gravité | Étapes | Attendu | Obtenu avant correction | État |
| --- | --- | --- | --- | --- | --- |
| B1 | S1, perte de données | Ouvrir l'appli dans deux onglets, noter une séance dans chacun | Les deux séances sont gardées | Le dernier onglet enregistré effaçait la séance de l'autre | corrigé. Existait en ligne |
| B2 | S3 | Stockage du téléphone plein, enregistrer, libérer de la place, réessayer | Une séance | La même séance deux fois. Idem pour une course | corrigé. Existait en ligne |
| B3 | S3 | Faire défiler un écran à sous-onglets | Les deux barres se suivent | Le haut des sous-onglets passait 13 px sous la barre principale | corrigé. Existait en ligne |
| B4 | S3 | Programme, ambiances autres que Foulée | Une couleur par phase | Fondations, Spécifique et Affûtage presque identiques | corrigé, écart mesuré entre toutes les phases |
| B5 | S4 | Profil vide, animations réduites, navigation au clavier | Pas d'arrêt vide | Un lien invisible et sans nom dans l'en-tête | corrigé. Ajouté par la refonte |
| B6 | S4 | Forme du jour à 430 px de large | Cinq notes sur une ligne | Le 5 seul sur une deuxième ligne | corrigé |
| B7 | S4 | Calendrier du mois | Mots coupés proprement | « Descen/tes », « Montée/s » sans tiret | corrigé |
| B8 | S4 | Courses, mode clair | Étiquette lisible | « Trop optimiste » rose pâle sur rose | corrigé |
| B9 | S4 | Courses et Analyse | Ponctuation collée | Espace avant une virgule, « : » et parenthèse seuls en début de ligne | corrigé |

Aucun autre bug n'a été trouvé par ces contrôles.

Pour B1, les deux onglets fusionnent leurs changements avant chaque enregistrement. Si le même élément est modifié des deux côtés, le dernier enregistrement l'emporte.

## Tests

Les 55 anciennes suites donnent **aucun nouvel échec** par rapport au premier tour et à la version en ligne. Elles comptent 1 010 contrôles réussis sur 1 092. Les autres échouaient déjà avant, tout comme 11 suites qui s'arrêtent en route : elles visent d'anciens écrans. Trois écarts ont été élucidés :

- lecture des angles des graphiques 3D : 24 sur 28 sur une machine chargée, 28 sur 28 au calme ;
- écriture du programme au démarrage : photo hebdomadaire du programme, envoyée après lecture du compte, déjà présente avant ;
- écran en largeur, page Programme : débordement mesuré pendant l'animation d'entrée, déjà relevé au premier tour.

| Domaine | Résultat |
| --- | --- |
| Navigation | 340 / 340 |
| Bannière | 200 / 200 |
| Ambiances | 93 / 93 |
| Interactions | 38 / 38 |
| Mouvement (étapes 4 et 5) | 20 / 20 et 27 / 27 |
| Génération et ouvertures | 13 / 13 |
| Ouverture de l'appli | 5 / 5 |
| Hors ligne | 12 / 12 |
| Accessibilité, contrôle automatique axe | 0 défaut dans les quatre ambiances |

## Non testé ici

- Un vrai iPhone : la fluidité des scènes 3D a été mesurée sur un navigateur d'ordinateur, sans carte graphique.
- Un vrai lecteur d'écran.
