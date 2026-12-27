# Étape 1 : diagnostic de Foulée

27 décembre 2026. Rapport seul : aucune ligne de l'application n'a été modifiée.

⚠️ DEGRADED: single-context (la critique a été faite par un seul relecteur, sans la seconde lecture indépendante que prévoit la méthode).

## En bref

Le fond est solide : coaching, douleur prise en compte partout, hors-ligne, accessibilité presque propre. Ce qui sépare Foulée des meilleures applis n'est pas un manque de fonctions, c'est un manque de **retenue** : trop de choses crient en même temps, et l'appli s'affiche trop lentement au premier lancement.

| Mesure | Note | Lecture |
| --- | --- | --- |
| Utilisabilité (10 heuristiques de Nielsen) | 27 / 40 | bon socle, surcharge visuelle |
| Qualité technique (audit) | 11 / 20 | accessibilité correcte, poids et cohérence à reprendre |

## Conditions de mesure

- Version examinée : la version de démonstration en attente (avec le coureur 3D), données fictives, écran 390 × 844. Les règles de style ont été analysées sur la version en ligne.
- 13 écrans capturés, dossier `avant/`. L'écran Rapport demande de choisir une période : il n'a pas été capturé.
- Vitesse simulée dans un navigateur de bureau ralenti 4 fois. Ce n'est pas une mesure sur un vrai téléphone.

## Ce qui ne va pas, par ordre de gravité

### 1. Le premier affichage est trop lent (grave)

L'application est un seul fichier de 1,9 Mo, 847 Ko une fois compressé.

| Réseau | Premier texte | Écran principal affiché | Blocage du téléphone |
| --- | --- | --- | --- |
| 4G correcte | 0,4 s | 2,4 s | 1,1 s, dont une tâche de 0,7 s |
| 4G lente | 0,7 s | 6,5 s | 1,0 s |

Repère habituel : écran principal sous 2,5 s, aucune tâche au-delà de 0,05 s. Après le premier lancement, la version hors ligne évite le téléchargement, mais pas le blocage.
**Piste :** sortir la 3D et les images du fichier principal et les charger après l'écran d'accueil.

### 2. Tout est mis en avant, donc rien ne l'est (grave)

- Sur l'accueil on voit d'un coup : paysage, titre, 3 pastilles, barre de rang, sélecteur, 2 boutons, graphique. L'écran compte 66 zones à toucher et 516 mots sur 2,6 hauteurs.
- Presque chaque bloc a une bordure lumineuse, un dégradé, une ombre et un relief. Le dégradé violet-bleu sert à la fois au bouton principal, à l'onglet actif, au menu et aux jauges.
- Les cartes sont imbriquées (28 cas relevés).
**Piste :** une seule chose éclairée par écran, le reste au calme.

### 3. Pas de vrai système (moyen)

227 couleurs écrites en dur, environ 45 tailles de texte, 25 arrondis, 30 durées d'animation. Conséquence : chaque écran a sa propre nuance, et un mode clair est impossible sans tout reprendre. Il n'y a aujourd'hui **aucun mode clair**.
**Piste :** environ 9 tailles, 4 arrondis, 5 durées, une seule source de couleurs.

### 4. L'identité ressemble à du jeu vidéo générique (moyen)

Le violet-bleu lumineux sur fond nuit est l'habillage le plus courant des applis de jeu et des pages générées. Le paysage, la lampe frontale et le coureur, eux, sont à Foulée.
**Piste :** construire l'identité sur ces trois éléments.

### 5. Accessibilité : quatre défauts précis (moyen)

Contrôle automatique WCAG 2.2 AA sur 13 écrans : 4 types de défauts, 9 écrans sans aucun.

- Rang : 6 textes trop peu contrastés dans la frise des paliers.
- Journal : 12 lignes de liste mal déclarées pour les lecteurs d'écran.
- Programme et Profil : un élément masqué reste atteignable au clavier, un par écran.

S'y ajoutent des zones à toucher petites : sur l'accueil, 41 sur 66 font moins de 44 px et 6 moins de 24 px. Le contrôle automatique ne remplace pas un essai avec un lecteur d'écran.

### 6. Mouvement permanent (léger)

23 animations en boucle. Le bouton « + » émet des ondes sans arrêt, même quand rien n'est à faire.
**Piste :** le mouvement répond à un geste ou marque un moment, il ne tourne pas en fond.

## Ce qui est réussi, à ne pas casser

- Un titre par écran, aucun débordement horizontal, position stable au chargement.
- La navigation à 5 entrées et le bouton Noter au centre : ce sont les repères de tous les jours.
- Le parcours de saison avec le coureur, la page Rang, les explications « Pourquoi cette séance ».
- Le ton : direct, sans jargon, il dit quand la science est incertaine.
- Le respect du réglage « réduire les animations ».

## Ce que les coureurs aiment et détestent ailleurs

**Source :** 1 718 avis publics de l'App Store (flux officiel d'Apple ; France, États-Unis, Royaume-Uni), jusqu'au 25 décembre 2026 : 518 sur Runna, 600 sur Strava, 600 sur Garmin Connect.
**Limites :** une seule source, uniquement iPhone, comptage par mots-clés. Les avis récents sont plus sévères que la note générale (4,8 pour Runna, 4,7 à 4,8 pour Strava, 4,3 à 4,4 pour Garmin Connect). Reddit n'a pas pu être consulté.

### Ce qu'ils détestent (avis de 1 à 3 étoiles)

| Sujet | Runna (181) | Strava (439) | Garmin (325) |
| --- | --- | --- | --- |
| Prix, essai, abonnement | 31 % | 24 % | 6 % |
| Bugs, plantages | 13 % | 16 % | 21 % |
| Données ou synchronisation perdues | 9 % | 5 % | 16 % |
| Interface confuse | 6 % | 3 % | 10 % |
| Mise à jour ou refonte subie | 0 % | 6 % | 12 % |
| IA ou voix artificielle rejetée | 14 % | 2 % | 2 % |
| Blessure, charge trop forte | 6 % | 0 % | 0 % |

### Ce qu'ils aiment (avis 5 étoiles)

| Sujet | Runna (285) | Strava (110) | Garmin (194) |
| --- | --- | --- | --- |
| Motivation, progrès visibles | 25 % | 9 % | 16 % |
| Plan clair, simple à suivre | 22 % | 5 % | 15 % |
| Souplesse, adaptation | 11 % | 0 % | 1 % |
| Données et analyses | 4 % | 3 % | 16 % |
| Amis, communauté | 2 % | 9 % | 5 % |

### Dans leurs mots

- « mais franchement, on se perd parmi toutes les fonctionnalités » (Runna, 2★, 6 septembre 2026, [App Store France](https://itunes.apple.com/fr/rss/customerreviews/id=1594204443/sortby=mostrecent/json))
- « But to many clicks to enter information to log an activity. » (Strava, 3★, 19 juin 2026, [App Store Royaume-Uni](https://itunes.apple.com/gb/rss/customerreviews/id=426826309/sortby=mostrecent/json))
- « The app is very complicated to navigate » (Garmin Connect, 3★, 16 septembre 2026, [App Store France](https://itunes.apple.com/fr/rss/customerreviews/id=583446403/sortby=mostrecent/json))
- « I enjoy the structure and advice it provides for improving my running. » (Runna, 5★, 26 septembre 2026, [App Store Royaume-Uni](https://itunes.apple.com/gb/rss/customerreviews/id=1594204443/sortby=mostrecent/json))

### Ce que Foulée doit en faire

1. **Ne pas subir la refonte.** Garder les mêmes onglets, les mêmes noms et les mêmes places. C'est le premier risque de ce chantier.
2. **Ne jamais perdre une donnée.** Sauvegarde vérifiée avant et après la refonte.
3. **Noter une séance en moins de gestes.** À mesurer avant et après.
4. **Montrer le progrès plus tôt** que le détail des calculs.
5. **Garder la prudence sur la charge** : c'est un vrai avantage, il mérite d'être visible.
6. **Rester calme sur l'IA.** L'effet de génération accompagnera le calcul du plan, sans prétendre qu'une IA écrit.

## Design de référence : Runna

Relevé sur le site public runna.com. Le site montre la marque, pas l'intérieur de l'application. Le même relevé sur strava.com est inexploitable (feuilles de style bloquées) et n'est pas utilisé.

- Fond blanc sur 59 % de la surface, noir doux `#161616` sur 18 %. Le corail `#f07561` n'occupe presque aucune surface : il signale, il ne décore pas.
- Deux polices (Inter et Manrope), échelle régulière, très grands titres serrés.
- Espacements sur une base de 4 px, 2 ombres, rayons surtout de 8 et 16 px.

**À retenir :** la discipline (un accent rare, une échelle fixe). **À ne pas copier :** leur corail, leurs polices, leurs mises en page.

## Alertes automatiques écartées après vérification

80 alertes de style relevées. Les 29 « barres latérales » de La science sont les encadrés « comment l'outil l'applique » : c'est un seul motif, à redessiner une fois. Les 7 « rebonds » viennent d'une seule scène. Le motif de quadrillage et les rayures décorent des images, pas du texte.
