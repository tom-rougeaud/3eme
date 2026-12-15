# Sources de « 3ème Prépa-Métiers » (manuel PDF + appli)

Ces fichiers fabriquent le manuel de mathématiques de 3e Prépa-Métiers (version élève et version professeur), les PDF par chapitre, les trois sujets blancs du brevet série professionnelle et l’appli publiée dans le dépôt `3eme`.
Programme : cycle 4 (arrêté du 17 juillet 2020, BO n° 31 du 30 juillet 2020), attendus de fin de 3e ; épreuve de mathématiques du brevet, série professionnelle (note de service du 2 septembre 2025, BO n° 33 du 4 septembre 2025).
Tous les résultats sont calculés et contrôlés par programme (`chk`) : une erreur de calcul arrête la construction.

## Organisation
- `content/` : les 10 chapitres (`c1.js` … `c10.js`), le glossaire visuel (`gl_c1.js` … `gl_c10.js`), les évaluations sur 20 (`evals3.js`), les trois sujets blancs (`dnb3.js`), « Ce que tu sais déjà » (`pont3.js`), les métiers (`metiers3.js`), les dessins et les données réelles (`sk3.js`, `kit3e.js`) ; `index.js` charge et vérifie le tout.
- `shared/` : `train.js` (moteur des exercices), `t1.js` … `t10.js` (documents de départ et exercices à support visuel, communs au manuel et à l’appli), `auto3.js` (automatismes du brevet).
- `lib/` : scènes au trait (`scenes3e.js`), pagination A4 (`paginate.js`), couverture, QR codes, KaTeX.
- `app/` : l’appli (`app3.js`, `app3.css`, `widgets.js` pour les simulateurs « Je manipule »).
- `style/` : charte du manuel et polices embarquées. `notice/` : la notice d’installation.

## Une notion, une page
🔎 Je découvre → 🧭 La méthode (étapes numérotées, reprises sur le dessin) → ✅ La solution → 📌 Je retiens et ⚠️ Attention → ✏️ À moi. La page « ✅ Je fais le point » de chaque chapitre porte le bilan et 10 automatismes du brevet.

## Construire
Prérequis : Node.js 18 ou plus, Python 3 avec `playwright` et `pypdf`, un Chromium ; `npm install` (KaTeX).

```
node test-train.js                     # documents de départ, exercices visuels et automatismes (60 000 + 150 000 tirages)
node lint3.js                          # contrôles pédagogiques (phrases, consignes, mots interdits, barèmes, supports)
python3 make3.py                       # manuel élève + professeur + PDF par chapitre + sujets blancs → build/
node build-app3.js ../index.html       # l’appli en un seul fichier
python3 test-app3.py "$PWD/../index.html"   # test de bout en bout (ordinateur et téléphone)
```

La version professeur (`build/maths-3e-serie-pro-professeur.pdf`) n’est pas publiée.

Données réelles : Wikipédia (épisodes des Simpson, statue de l’Unicorn Gundam), Shueisha (One Piece), The Pokémon Company, JeChange et centre d’aide Netflix, CNC (fréquentation 2025), IFAB (lois du jeu). Les entreprises, clubs et jeux des exercices sont inventés.

Tom Rougeaud · licence CC BY-NC 4.0.

## Lecture des réponses saisies (déc. 2026)
`shared/answer.js` (`MCVR`) lit toutes les saisies libres de l’appli : moins (`-` `−` `–` « moins »), virgule ou point, fraction `a/b` `a÷b`, fois `* × · x X`, puissance `^2` `²`, racine `√` `racine(`, phrases (« la réponse est 12 km »), unités (une unité fausse est refusée), expressions en x (comparées par calcul numérique), mots (oui/non, casse, accents). Une valeur déjà arrondie n’accepte pas un nombre plus long (8,54 pour 8,5). Aucun `eval`.
Sur téléphone, une barre de touches (− / × ÷ ^ ² √ ( ) x π, et ABC/123 pour changer de clavier) apparaît au-dessus du clavier dans les champs de réponse.
Contrôle : `node test-answers.js` fabrique des écritures justes (à accepter) et fausses (à refuser) pour toutes les questions ; résultat attendu : 0 refus à tort, 0 acceptation à tort.

## Déroulé identique au manuel (déc. 2026)
L’appli suit le manuel imprimé **page par page** : sommaire du chapitre (`#/c1`), puis un écran par page du manuel (`#/c1/p11`) avec un bandeau fixe « Page 11 du manuel », les mêmes numéros d’exercices et les boutons page précédente / suivante. L’évaluation (2 pages) forme un seul écran. Les contenus absents du manuel (exercice résolu, simulateur, mots à connaître) sont rangés dans `#/c1/bonus`, « hors manuel ».
L’ordre vient de `content/pages3.json`, écrit par `python3 make3.py --eleve` (relevé de chaque bloc de chaque page du PDF). Après toute modification du manuel : relancer `make3.py`, puis `node build-app3.js ../index.html`. `test-app3.py` vérifie bandeau, numéros et contenu de chaque page.
