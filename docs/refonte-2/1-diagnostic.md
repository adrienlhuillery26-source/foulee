# Deuxième tour, étape 1 : diagnostic de la refonte

27 décembre 2026. Rapport seul : l'application n'a pas été modifiée.

⚠️ DEGRADED: single-context (un seul relecteur, sans la seconde lecture indépendante que prévoit la méthode).

## En bref

Le premier tour a changé l'habillage. **Il n'a pas changé l'usage** : même contenu affiché, même nombre de gestes, même temps d'ouverture. C'est là que se joue ce deuxième tour.

| Note (jugement du relecteur) | Premier diagnostic | Aujourd'hui |
| --- | --- | --- |
| Utilisabilité, 10 critères de Nielsen | 27 / 40 | 28 / 40 |
| Qualité technique | 11 / 20 | 13 / 20 |

## Acquis, à ne pas rouvrir

- Logo, icône et ouverture d'origine.
- Quatre ambiances au choix (Foulée, Frontale, Couloir, Relief).
- Identité 3D, coureur réaliste en bas de page et sur le parcours, aucun coureur sur les graphiques.
- Cinq onglets, mêmes noms, mêmes places. Aucun champ prérempli.

## Ce qui reste à améliorer, par ordre d'importance

### 1. Noter la séance prévue redemande ce que l'appli sait déjà

Après « Je l'ai faite », le formulaire rappelle la séance prévue (sortie longue, 90 min), puis demande de choisir le type dans une liste de 21 et de taper la durée. Le minimum pour enregistrer est le type, la durée et l'effort : **6 gestes, plus le clavier**. Le formulaire mesure 1,6 écran.

**Piste :** un bouton « Comme prévu » qui reprend le type et la durée quand on appuie dessus. Il resterait l'effort et l'enregistrement : 4 gestes, sans clavier. Les champs restent vides tant qu'on n'appuie pas. À valider, car cela touche à la règle « ne jamais préremplir ».

### 2. Le contenu commence trop bas

Sur un écran de 844 points, le titre arrive entre 294 et 359, et le premier bloc utile entre 374 et 687 selon la page (Rang mis à part : son titre est sous l'écusson). Le décor occupe donc un bon tiers de l'écran à chaque visite.

**Piste :** garder le grand décor sur l'accueil, le réduire sur les autres pages.

### 3. Des commandes que rien ne signale

« Ajuster la séance » (décaler, plus facile, plus dur) ressemble à un simple titre : aucune flèche n'indique que cela s'ouvre. Même défaut pour « Ta route dans Or » sur la page Rang.

### 4. Trois célébrations en même temps

À l'enregistrement, le coureur franchit l'arrivée pendant que s'affichent la bannière de quête et le message « Séance enregistrée ». Aucune des trois n'est lisible.

**Piste :** l'arrivée d'abord, puis un seul message qui regroupe le reste.

### 5. L'ouverture n'est pas plus rapide

| Réseau simulé, processeur ralenti 4 fois | En ligne | Refonte |
| --- | --- | --- |
| 4G | 2,39 s | 2,47 s |
| 4G lente | 4,83 s | 4,58 s |

Écarts trop faibles pour conclure. La mesure va jusqu'à la fin de l'animation d'ouverture. Ce n'est pas une mesure sur un vrai téléphone.

### 6. Le système de style n'est pas terminé

71 valeurs de taille de texte dans le code et jusqu'à 14 tailles visibles sur un même écran (Rang). Il reste 132 couleurs écrites en dur hors du socle commun. L'échelle créée au premier tour existe, mais une partie des écrans ne l'utilise pas.

### 7. Zones à toucher trop petites

| Écran | Zones sous 44 points | Total |
| --- | --- | --- |
| Science | 14 | 29 |
| Profil | 13 | 19 |
| Journal | 12 | 44 |
| Réglages | 11 | 20 |
| Accueil, Programme | 7 chacun | 19 et 11 |

Deux zones font moins de 24 points, une sur l'accueil et une dans Programme.

### 8. Un défaut propre à Couloir

Sur la page Profil, le dossard 3D chevauche la bande jaune du panneau. Voir `captures/defauts.webp`.

## Ce qui est réussi

- Contrôle automatique d'accessibilité : aucun défaut relevé dans Foulée, Couloir et Relief. Il ne remplace pas un essai avec un lecteur d'écran.
- Aucun débordement horizontal.
- Les erreurs de saisie disent quoi faire, au bon endroit.
- Les ambiances claires sont lisibles et ont chacune leur caractère.

## Correction du premier diagnostic

Il annonçait 516 mots et 66 zones à toucher sur l'accueil, dont 41 trop petites. Ce comptage incluait le contenu replié. **Les vrais chiffres sont 208 mots, 19 zones, dont 7 trop petites.** La surcharge de l'accueil était donc surestimée.

## Ce que disent les coureurs

Le relevé du premier tour date du même jour (1 718 avis App Store sur Runna, Strava et Garmin Connect) : il reste valable et n'a pas été refait. Voir `../refonte/1-diagnostic.md`.

**Deuxième source essayée : Hacker News.** Elle est maigre : 102 commentaires correspondaient aux mots cherchés, la plupart hors sujet, et rien d'utile sur Runna. Trois sont retenus, à lire comme des exemples et non comme une tendance.

- « I wanted an "invisible app"—something that just tells me what to do tomorrow without making me scroll through a feed. » ([16 janvier 2026](https://news.ycombinator.com/item?id=46646288), par l'auteur d'une appli concurrente)
- « you have to have internet connection to see anything » (Garmin Connect, [14 février 2026](https://news.ycombinator.com/item?id=47010420))
- « early in 2024 they changed their Connect app to be significantly less usable, angering their core use base » (Garmin Connect, [21 janvier 2025](https://news.ycombinator.com/item?id=42781408))

**Ce que cela confirme :** dire quoi faire tout de suite, marcher hors ligne, ne pas déplacer les repères.

## Deux références de plus

Relevées sur les sites publics de deux applis françaises. Ils montrent la marque, pas l'intérieur des applis.

| | Campus Coach | RunMotion |
| --- | --- | --- |
| Fond | noir sur 40 % de la surface, gris clair 23 % | presque blanc sur 69 % |
| Accent | terre cuite `#a0361b`, 5 % | vert vif `#33e8a6`, moins de 1 % |
| Titres | Anton, très grands et serrés | Inter très gras |

**À retenir :** l'accent est rare chez les deux, comme chez Runna. **À ne pas copier :** leurs couleurs, leurs polices, leurs mises en page.

## Conditions de mesure

- Démo locale, données fictives, écran 390 × 844, navigateur de bureau. Le bandeau « Aperçu » des captures n'existe que dans la démo.
- L'écran Rapport n'est pas capturé : il demande de choisir une période.
- Détecteur de style : 81 alertes, surtout deux motifs répétés (36 barres latérales, 28 cartes imbriquées).

## Suite proposée

1. **Identité** : rien à rechoisir, les réponses sont déjà données.
2. **Socle** : finir l'échelle de textes et de couleurs, mettre Figma à jour.
3. **Écrans** : points 1 à 4, 7 et 8.
4. **Mouvement** : une seule célébration à la fois.
5. **Vitesse** : point 5.
6. **Vérification et livraison** : tests, avant et après, vidéo, demande de fusion.
