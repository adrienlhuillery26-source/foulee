# Deuxième tour, étape 6 : optimisation

Mesures sur la démo, téléphone simulé (393 à 430 px), sans carte graphique. « Avant » est la version de l'étape 5 avec la nouvelle bannière. Ces chiffres servent à comparer deux versions entre elles ; ils ne disent pas la vitesse exacte sur un vrai iPhone.

## Vitesse

Processeur ralenti 4 fois, médiane de 3 passages, deux séries de mesures.

| Geste | Avant | Après |
| --- | --- | --- |
| Ouvrir un rapport de séance | 408 à 459 ms | 293 à 333 ms |
| Ouvrir un autre rapport | 291 à 352 ms | 120 à 210 ms |
| Revenir au journal | 196 à 207 ms | 31 à 45 ms |
| Blocages au lancement (cumul) | 2126 à 2135 ms | 1877 à 1973 ms |

Pas de gain net sur l'affichage de la première image (résultats contradictoires d'une série à l'autre), ni sur Accueil, Programme, Analyse et Rang.

Scène d'arrivée, processeur normal : 39 à 41 images par seconde avant, 60 après. Les confettis passent de 47-54 à 54.

## Ce qui a changé

- Rapport de séance : l'« avant » et l'« après » ne reconstruisent plus deux programmes dont le rapport ne se sert pas. Textes comparés sur 50 écrans, dont tous les rapports de la démo : aucun écart.
- Bannière de niveau : mesurée seulement quand son contenu, la largeur ou l'ambiance changent.
- Décor : un plan préparé par image au lieu de deux, et les deux derniers paysages gardés prêts.
- Scène d'arrivée : le paysage caché dessous se met en pause ; si l'appareil peine, la définition baisse toute seule.
- Coureur de bas de page : image de 365 à 261 Ko, préparée en arrière-plan après l'ouverture.

## Poids du premier chargement

| | Avant | Après |
| --- | --- | --- |
| Page (compressée) | 448 Ko | 449 Ko |
| Coureur | 365 Ko | 261 Ko |
| Polices | 58 Ko | 58 Ko |
| Total | 871 Ko | 768 Ko (-12 %) |

Les polices sont demandées dès le début du chargement.

## Hors ligne

- Réseau très lent : au bout de 2,5 s, la copie du téléphone s'ouvre au lieu d'attendre.
- Site en panne : la copie s'ouvre au lieu d'une page d'erreur.
- Mise à jour : les images et polices inchangées ne sont pas retéléchargées.

12 cas vérifiés sur 12 (lent, panne, avion, mise à jour).

## Accessibilité

- Contrôle automatique (axe) : aucun défaut relevé.
- Contour visible au clavier sur les éléments parcourus, pas de débordement à 320 px.
- Quatre titres sautaient un niveau pour les lecteurs d'écran : corrigés.
- Non testé avec un vrai lecteur d'écran ni sur un vrai téléphone.

## Régression

Navigation 340/340, interactions 38/38, ambiances 93/93, bannière 200/200, étape 4 20/20, étape 5 27/27, génération 13/13, ouverture 5/5, version téléphone sans erreur.
