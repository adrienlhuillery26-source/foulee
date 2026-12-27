# Deuxième tour, étape 4 : construction en 3D et motion design

Règle suivie : chaque amélioration d'usage prend la forme d'un objet en relief ou d'un mouvement qui explique ce qui se passe. Aucune fonction ni donnée retirée.

## Ce qui change

| Où | Avant | Après |
| --- | --- | --- |
| Noter la séance prévue | 6 gestes et le clavier | 4 gestes, sans clavier : « Je l'ai faite », « Comme prévu », l'effort, « Enregistrer » |
| Bouton « Comme prévu » | absent | La séance est dessinée en blocs 3D. À l'appui, deux plaques tournent dans l'air et se posent dans les champs Type et Durée |
| Échelle d'effort | dix boutons identiques | Dix dalles de plus en plus épaisses, du vert au rouge ; l'appui se propage jusqu'à la note choisie |
| Fin de séance | arrivée, message et récompense en même temps | L'arrivée d'abord, puis une seule plaque 3D qui se déplie avec la récompense |
| Pages autres que l'Accueil | titre à 314 px du haut (Foulée) | titre à 246 px, soit 68 px gagnés |
| Ambiance Couloir | l'objet 3D passait sur la bande du dossard | il est posé dessus, comme sur un podium |
| Tableau des allures | lignes plates | une dalle par zone, plus épaisse quand l'effort monte, qui se redresse au défilement |
| Icône sur le téléphone | ouverture simple | raccourcis Calendrier, Programme, Rang et quêtes (Android ; iPhone ne les affiche pas) |

![Gestes](captures/etape-4-gestes.webp)
![Couloir](captures/etape-4-couloir.webp)

## Ce qui est protégé

- Les champs restent vides tant qu'on n'appuie pas sur « Comme prévu ». Le bouton n'apparaît pas pour un test chrono ni une course.
- Une douleur signalée affiche son message tout de suite, sans fête.
- Mouvement réduit : les champs se remplissent et le message s'affiche directement.

## Vérifications

| Contrôle | Résultat |
| --- | --- |
| Nouveaux gestes, rang gagné, douleur, mouvement réduit | 20/20 |
| Navigation et débordements | 340/340 |
| Interactions | 38/38 |
| Ambiances | 93/93 |
| Génération et ouvertures | 13/13 |
| Animation d'ouverture | 5/5 |
| Accessibilité automatique (Foulée, Couloir, Relief) | 0 défaut |
| Hors ligne | fonctionne |
| Poids compressé | 445 Ko, contre 442 Ko |

Ces contrôles ont tourné juste avant une dernière retouche d'une phrase d'aide (« et ta douleur si tu en as »).

Fluidité, processeur ralenti 4 fois : 59 à 60 images par seconde pour « Comme prévu » et l'effort. **La fin de séance reste lourde** : environ 10 images par seconde pendant l'arrivée, avant comme après, et 17 contre 19 quand le message s'affiche. Sans ralenti : 40 puis 47 (39 puis 51 avant). La machine de test n'a pas de carte graphique, un téléphone fait mieux. À alléger à l'étape 6.

## Retours sur l'aperçu (27 décembre)

| Défaut signalé | Cause | Correction |
| --- | --- | --- |
| « Ta nuit » et « Forme du jour » collés aux bords | l'ambiance ajoutait un cadre sans marge intérieure | deux vrais panneaux, avec marge et espace entre eux |
| Pastille carrée dans un sélecteur arrondi | arrondis différents | la pastille suit son rail |
| Jours du calendrier illisibles | ils héritaient du relief du grand compte à rebours | texte net, jour au-dessus du chiffre |
| Bannière de rang coupée | « Sur cet appareil » l'écrasait au-delà de 420 px | mention masquée sur téléphone, bannière qui se resserre seule |

Mes contrôles s'arrêtaient à 390 px de large. Ils vont maintenant de 320 à 440 px : 7 combinaisons d'ambiance et de largeur sur tous les écrans sans défaut, bannière 160/160 (rangs et séries les plus longs).

![Retours](captures/etape-4-retours.webp)
