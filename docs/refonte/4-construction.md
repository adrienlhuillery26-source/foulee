# Étapes 4 à 6 : construction, mouvement, optimisation

## 4. Construction

- **Logo « Les foulées »** partout : ouverture, en-tête, icônes de l'écran d'accueil, version masquable et version monochrome. Sources : `logo/*.svg`, fabriquées par `logo/mark.js` et `logo/render.js`.
- **Graphiques** : les trois couleurs de série de chaque nouvelle ambiance ont été passées au validateur (clarté, saturation, daltonisme, contraste). Quatre jeux échouaient (Frontale clair et sombre, Relief clair et sombre) et un sortait de la plage de clarté (Couloir sombre). Tous sont recalés et passent. La palette d'origine de Foulée n'a pas été touchée.
- **Manifeste** : catégories et icône monochrome ajoutées. Adresse et identité de l'application inchangées, pour que l'installation existante se mette à jour.

## 5. Mouvement

| Moment | Effet | Durée |
| --- | --- | --- |
| Ouverture | les trois bonds se posent l'un après l'autre en relief, puis la caméra passe sous le dernier | 1,3 s, un appui l'abrège |
| Changer d'ambiance | un voile à la forme du décor : faisceau, couloirs, courbes de niveau, hexagone | 0,7 s, aucun appui bloqué |
| Programme créé ou modifié | la carte du parcours se dessine en points d'après sa vraie forme, puis apparaît | 1,7 s, un appui montre tout |
| Séance du jour recalculée | le nouveau titre se dessine de la même façon | 0,8 s |

- Durées et courbes des états ramenées à une échelle commune : `--mo-q` 0,16 s, `--mo-f` 0,24 s, `--mo-e`.
- **Bibliothèques non ajoutées** : GSAP et le moteur complet de l'effet de génération (122 Ko) auraient alourdi l'application pour des effets que le code présent sait faire. React Bits demande React, que l'application n'utilise pas.
- L'ouverture par transition de vue du navigateur a été essayée puis abandonnée : elle faisait planter le navigateur de test lors de choix rapides.
- « Réduire les animations » coupe tous ces effets.

## 6. Optimisation

| Version | Premier téléchargement compressé |
| --- | --- |
| En ligne aujourd'hui (sans coureur 3D) | 474 Ko |
| Démo du diagnostic (avec coureur 3D) | 847 Ko |
| Étape 3 | 911 Ko |
| **Maintenant** | **444 Ko** |

- Images du coureur et polices sorties du fichier, chargées à la demande et gardées hors ligne. Code et styles compactés à la fabrication (`build.py`).
- Icônes : 600 Ko avant, 19 Ko après.
- Application utilisable, navigateur de bureau ralenti 4 fois, profil vide, comparée à la version en ligne : voir `5-verification.md`.
