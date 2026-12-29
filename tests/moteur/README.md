# Tests du moteur d'entraînement

Ces tests exécutent le vrai code de l'appli (`source/app.html`) dans Chromium : aucun calcul n'est recopié.

| Fichier | Rôle |
|---|---|
| `corrections.js` | une vérification au moins par correction du moteur |
| `sim.js`, `cas.js` | profils de coureurs et plans générés (2 520 plans, plus 516 cas : âge, blessure, mode, courses A, B et C, 1 600 cas croisés et 600 avec un objectif à long terme) |
| `controle_plans.py` | critères d'un plan, avec la semaine et la valeur fautive |
| `adaptation.js`, `controle_adaptation.py` | coureurs suivis jour par jour, 27 coureurs avec 30 imprévus, seuls ou combinés (maladie, arrêt, douleur, course ajoutée…) |
| `reference.json` | plans en échec connus, par critère : le total ne doit jamais monter |

```bash
npm i -D playwright && npx playwright install chromium   # une seule fois
python3 tests/moteur/lancer.py            # passage court
python3 tests/moteur/lancer.py complet    # tout (compter 50 minutes, surtout les imprévus)
python3 tests/moteur/lancer.py complet --plans   # les 5 236 plans seuls, environ 7 minutes
APPLI=/chemin/ancienne.html node tests/moteur/corrections.js   # comparer avec une autre version
```
