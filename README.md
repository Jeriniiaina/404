

# Sac à dos 0–1 — compte rendu

**Groupe :** 4 étudiants · **Mention et niveau :** M1 — mention : ESIIA

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| MIISAHERIVELO Nithael Fy Jegi| @Nithael |
| RAZAFIMANDIMBY Jeriniaina | @Jeriniiaina |
| RAKOTO ANTOINE Njara Tinasoa | @Yukii965 |
| RAKOTONIRINA Ando Fanambinantsoa | @andofanambinantsoa18-ui |

| | |
|---|---|
| **Dépôt** | https://github.com/Jeriniiaina/404.git |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui / Non |
| **Date du dernier commit** | 02/12/26 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3.10.0 (résultat de `python --version`) |
| **Bibliothèques utilisées** (et pourquoi) | `random` et `math` (bibliothèque standard : générateur pseudo-aléatoire et exponentielle du softmax) ; `json` et `csv` (bibliothèque standard : lecture des instances, écriture des mesures) ; `matplotlib` (courbe de la partie 3) |
| **Générateur pseudo-aléatoire** | `random.Random(graine)` de Python, un générateur créé par graine au début de chaque mesure. Un seul appel à `rng.random()` par choix d'objet. |
| **Graines** | 101, 202, 303 |
| **Tentatives par graine et par réglage** | 300 |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
pip install matplotlib
python -m experiences.exp_controle           # Partie 1 : cours_3 et impossible_3
python -m experiences.exp_qualite6           # Partie 2 : Q5, Q6 (qualite_6)
python -m experiences.exp_compromis10        # Partie 3 : mesures, CSV, courbe
python -m experiences.exp_approfondissement  # Approfondissement : CSV
```

Organisation du dépôt :

```
README.md                 compte rendu
instances/                instances JSON fournies par le sujet
src/sac.py                valider, choisir (uniforme/glouton/softmax), tentative, solveur_budget
src/qualites.py           qualites (valeur, densité) et normalisation min-max
experiences/              un script par expérience (voir commandes ci-dessus)
resultats/                CSV bruts et courbe de température
```

Format de nos fichiers CSV (une ligne par réglage et par graine) :

- `resultats/compromis_10.csv` : `reglage` (uniforme, glouton ou T=…), `T` (température, vide pour l'uniforme), `graine`, `tentatives` (300), `succes` (tentatives réussies), `taux` (succes / tentatives).
- `resultats/approfondissement.csv` : `famille` (independante ou correlee), `n` (nombre d'objets), `pourcentage` (70, 90 ou 100), `V` (cible = ⌈pourcentage × optimum⌉), `methode` (uniforme, glouton, softmax_0.15), `graine`, `tentatives`, `succes`, `taux`.

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 7 | 12 | Rejeté : poids 7 > K = 6 |
| (1, 0, 0) | {A} | 4 | 7 | Rejeté : poids 4 ≤ 6 mais valeur 7 < V = 10 |
| (0, 1, 1) | {B, C} | 6 | 10 | Accepté : 6 ≤ 6 et 10 ≥ 10 |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Le premier objet est tiré uniformément : probabilité 1/3 pour chacun de A, B, C.
- Premier objet A (poids 4) : il reste une capacité de 2, ni B ni C (poids 3) ne tient. Échec.
- Premier objet B : il reste 3, seul C tient, on l'ajoute, poids 6 et valeur 10. Succès.
- Premier objet C : même raisonnement avec B. Succès.

P(succès) = 2/3 ≈ 0,667.

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : les objets sont une liste de couples `(poids, valeur)`, l'indice dans la liste est l'indice de l'objet. Une décision (et donc un témoin) est la liste des indices des objets pris (ceux tels que xᵢ = 1). L'absence de témoin est `None`.
- Ce que vérifie notre fonction de validation, dans quel ordre : (1) pas de doublon dans les indices, (2) tous les indices sont dans [0, n−1], (3) poids total ≤ K, (4) valeur totale ≥ V.
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête : on part du sac vide. À chaque étape, on teste d'abord valeur ≥ V (succès : on renvoie le sac après l'avoir validé). Sinon on liste les objets non utilisés qui tiennent encore. Si la liste est vide, on renvoie `None`. Sinon on tire un objet avec `choisir` et on l'ajoute. Une nouvelle tentative repart du sac vide.

### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | 300 | 188 | 0.627 |
| `cours_3` | 202 | 300 | 206 | 0.687 |
| `cours_3` | 303 | 300 | 208 | 0.693 |
| **Total** | | 900 | 602 | 0.669 |

Écart entre notre prédiction et notre mesure, et explication :

Prédiction 2/3 ≈ 0,667, mesure 602/900 ≈ 0,669 : l'écart est d'environ 0,002. L'écart-type attendu sur 900 tentatives est √(p(1−p)/900) ≈ 0,016, donc la mesure est compatible avec la prédiction. Les taux par graine varient davantage (écart-type ≈ 0,027 pour 300 tentatives), ce qui explique 0,627 pour la graine 101. (Une première version avec `rng.choice` donnait 595/900 ≈ 0,661 ; le passage à un seul `rng.random()` par choix, demandé par le sujet, change la suite de nombres tirée, donc les valeurs par graine.)

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

- `impossible_3` (V = 11), budget 300, graine 101 : réponse `INCONNU`, pas de témoin.
- `cours_3` (V = 10) : … (à compléter après avoir lancé `solveur_budget(cours_3, 6, 10, 300, 101)`)

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

L'absence de réussite après plusieurs tentatives ne constitue pas une preuve suffisante de l'impossibilité de trouver une solution. En effet, les résultats dépendent d'un tirage aléatoire : le solveur n'explore qu'un échantillon des sacs possibles et peut avoir manqué une solution. Il ne faut donc jamais conclure « NON » sur la seule base de tentatives infructueuses.

Ce qu'on peut conclure : si une tentative réussit, la réponse `OUI` est certaine, car le témoin est vérifié par le validateur. Ce qu'on ne peut pas conclure : l'inexistence d'une solution. Sur `impossible_3`, aucune solution n'existe (le meilleur sac vaut 10 < 11), mais le solveur ne peut pas le prouver, il répond seulement `INCONNU`.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

Instance : K = 10, V = 25, un objet (poids 9, valeur 19) et cinq objets (poids 2, valeur 5).

- Premier choix du glouton par valeur : l'objet (9, 19), de valeur maximale ; conséquence sur le remplissage : il reste une capacité de 1, plus aucun objet ne tient, la valeur finale est 19 < 25. Échec systématique (0 %).
- Premier choix du glouton par densité : un objet (2, 5), de densité 2,5 contre 19/9 ≈ 2,11 ; conséquence sur le remplissage : on prend successivement cinq petits objets, poids 10 et valeur 25. Succès systématique (100 %).

### Question 4 — notre tirage pondéré

Sans scores : `choisir` tire u dans [0, 1[ avec `rng.random()` et renvoie le candidat d'indice `int(u × nombre de candidats)`. Glouton (T = 0) : on garde les candidats de score maximal et on tire uniformément parmi eux avec le même u. Softmax (T > 0) : m = score maximal parmi les candidats, aᵢ = exp((qᵢ − m)/T), Pᵢ = aᵢ / Σ aⱼ ; on parcourt les candidats en cumulant les Pᵢ et on renvoie le premier dont le cumul dépasse strictement u. Si les arrondis empêchent tout dépassement, on renvoie le dernier candidat (`return` placé après la boucle). Un seul appel à `rng.random()` par choix.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | 7/4 = 1,75 | 1 | 0,5350 | 0,5350 |
| B | 5/3 ≈ 1,667 | exp(−0,833) ≈ 0,4346 | 0,2325 | 0,7675 |
| C | 5/3 ≈ 1,667 | ≈ 0,4346 | 0,2325 | 1,0000 |

Somme des probabilités : 1 · Objet tiré pour u = 0,60 : **B** (0,5350 ≤ 0,60 < 0,7675).

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (100 000 tirages, graine 101, T = 0,10, densités brutes ; la fréquence observée est le compteur de chaque objet divisé par 100 000) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | 0,5350 | 0,5323 |
| B | 0,2325 | 0,2349 |
| C | 0,2325 | 0,2329 |

Mesures sur `qualite_6` (graines 101, 202, 303 ; 300 tentatives par graine ; pour les gloutons, la normalisation min-max ne change pas l'ordre des scores donc pas le résultat) :

| Politique | Succès / tentatives | Taux |
|---|---|---|
| Uniforme | ≈ 755 / 900 (taux par graine : 0,840 ; 0,850 ; 0,827) | ≈ 0,839 |
| Glouton par valeur | 0 / 900 | 0,000 |
| Glouton par densité | 900 / 900 | 1,000 |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

Oui. Le glouton par valeur tombe dans le piège de l'objet (9, 19), alors que le glouton par densité remplit le sac avec cinq objets (2, 5). L'uniforme échoue seulement si le premier tirage est le gros objet (probabilité 1/6), car dès qu'un petit objet est pris le gros ne tient plus (2 + 9 > 10) : taux théorique 5/6 ≈ 0,833, mesuré ≈ 0,839. Les gloutons n'ont aucun hasard : ils suivent toujours la même séquence de choix, d'où 0 % et 100 % exacts. La valeur est un mauvais critère ici car elle ignore le poids consommé ; la densité mesure la valeur par unité de capacité, qui est justement la ressource limitée.

*Bug repéré par la vérification de la question 6 :* une première version de `choisir` renvoyait B avec une fréquence de 0 et C avec ≈ 0,47 (au lieu de 0,2325), et la question 5 donnait C pour u = 0,60. Cause : le `return candidats[-1]` était indenté à l'intérieur de la boucle. Corrigé en le plaçant après la boucle ; les fréquences observées collent ensuite aux probabilités.

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` (A = (4, 7), B = C = (3, 5), plus 7 objets (3, 1) ; K = 6, V = 10) : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

- Si le tirage favorise presque toujours le plus grand score : c'est le glouton par densité. A (densité 1,75) est toujours pris en premier ; il reste une capacité de 2, plus rien ne tient (tous les autres pèsent 3). Valeur 7 < 10, échec. Taux attendu ≈ 0 %.
- Si les dix objets sont presque équiprobables : c'est l'uniforme. Le premier tirage tombe sur un des 7 objets (3, 1) avec probabilité 7/10 : il est alors impossible d'atteindre 10 (au mieux 1 + 5 = 6). Pour réussir, il faut tirer B ou C en premier (2/10) puis l'autre au deuxième tirage parmi 8 candidats admissibles (1/8). Taux attendu ≈ 2/10 × 1/8 = 2,5 %.
- Le meilleur réglage devrait être un compromis : une température assez basse pour favoriser B et C sans toujours tomber sur A.

Ces prédictions sont confirmées par les mesures ci-dessous (uniforme 0,0222 pour 0,025 prédit, glouton 0,000).

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

Source : `resultats/compromis_10.csv`.

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | 20 / 900 | 0,0222 |
| Glouton par densité (T = 0) | 0 / 900 | 0,0000 |
| T = 0,05 | 341 / 900 | 0,3789 |
| T = 0,15 | 503 / 900 | 0,5589 |
| T = 0,30 | 390 / 900 | 0,4333 |
| T = 0,70 | 121 / 900 | 0,1344 |
| T = 2 | 42 / 900 | 0,0467 |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](resultats/courbe_temperature.png)

**Meilleur réglage essayé :** T = 0,15, avec 503/900 ≈ 0,559, soit environ 25 fois mieux que l'uniforme (0,022). Le glouton est à 0 %. « Meilleur essayé » veut dire parmi les 5 températures testées : l'optimum exact se situe quelque part entre 0,05 et 0,30 et n'a pas été affiné.

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

Une tentative ne réussit que si B et C sont pris tous les deux (poids 6, valeur 10). Deux tirages comptent donc.
- **Premier tirage** : il faut éviter A et les objets (3, 1). Avec les densités normalisées, A vaut 1, B et C valent ≈ 0,94, les objets (3, 1) valent 0. À T = 0,15, P(A) ≈ 0,42, P(B) = P(C) ≈ 0,29, et les 7 petits objets pèsent ≈ 0,4 % au total. Tirer A est un échec (il reste 2 de capacité). À T = 0,05, A écrase les autres (P(B ou C) ≈ 0,38) : le premier tirage échoue trop souvent.
- **Deuxième tirage** : après B (ou C), il reste 3 de capacité. A ne tient plus ; restent l'autre objet (B ou C) et les 7 petits objets. À T = 0,15, P(bon objet) ≈ 0,99. À T = 0,70 ou 2, ces 8 candidats deviennent presque équiprobables, donc cette probabilité tend vers 1/8, et le premier tirage tombe souvent sur un petit objet, ce qui rend la réussite impossible.
- Le taux est donc à peu près P(B ou C au 1er tirage) × P(bon objet au 2e tirage) ≈ 0,57 × 0,99 ≈ 0,565 à T = 0,15 (mesuré 0,559). Un T bas gagne sur le deuxième facteur mais perd sur le premier (A trop favorisé) ; un T haut fait l'inverse. D'où une courbe en cloche avec un pic vers T = 0,15.

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : `resultats/approfondissement.csv`. Commande : `python -m experiences.exp_approfondissement`. Méthodes : uniforme, glouton par densité, softmax T = 0,15 (densités normalisées). Graines 101, 202, 303, 300 tentatives par graine. Cible V = ⌈pourcentage × optimum⌉. La capacité K vaut bien la moitié du poids total pour les six instances (73, 221, 292, 96, 216, 414).

Taux global sur les 3 graines (900 tentatives) :

| Famille | n | % opt | V | Uniforme | Glouton | Softmax 0,15 |
|---|---|---|---|---|---|---|
| independante | 12 | 70 | 86 | 0,543 | 1,000 | 0,809 |
| independante | 12 | 90 | 110 | 0,063 | 1,000 | 0,163 |
| independante | 12 | 100 | 122 | 0,020 | 1,000 | 0,040 |
| independante | 24 | 70 | 211 | 0,359 | 1,000 | 0,986 |
| independante | 24 | 90 | 271 | 0,000 | 1,000 | 0,132 |
| independante | 24 | 100 | 301 | 0,000 | 1,000 | 0,000 |
| independante | 48 | 70 | 410 | 0,448 | 1,000 | 0,976 |
| independante | 48 | 90 | 527 | 0,000 | 1,000 | 0,034 |
| independante | 48 | 100 | 585 | 0,000 | 0,000 | 0,000 |
| correlee | 12 | 70 | 124 | 1,000 | 1,000 | 1,000 |
| correlee | 12 | 90 | 159 | 0,536 | 1,000 | 0,597 |
| correlee | 12 | 100 | 176 | 0,009 | 0,000 | 0,020 |
| correlee | 24 | 70 | 257 | 1,000 | 1,000 | 1,000 |
| correlee | 24 | 90 | 330 | 0,763 | 1,000 | 1,000 |
| correlee | 24 | 100 | 366 | 0,001 | 0,000 | 0,057 |
| correlee | 48 | 70 | 514 | 1,000 | 1,000 | 1,000 |
| correlee | 48 | 90 | 661 | 0,703 | 1,000 | 0,990 |
| correlee | 48 | 100 | 734 | 0,000 | 0,000 | 0,000 |

1. Deux cibles sur la même instance : sur `independante_12`, le softmax passe de 0,809 (70 %) à 0,163 (90 %) puis 0,040 (100 %) ; l'uniforme de 0,543 à 0,063 puis 0,020. Une cible plus haute laisse moins de sacs valables, donc les méthodes aléatoires échouent davantage. Le glouton, lui, reste à 1,000 sur cette instance : il est déterministe et son unique séquence de choix atteint l'optimum.
2. Les trois tailles à fraction d'optimum fixée : sur `independante`, à 70 %, softmax 0,809 / 0,986 / 0,976 pour n = 12 / 24 / 48 et uniforme 0,543 / 0,359 / 0,448 ; à 90 %, softmax 0,163 / 0,132 / 0,034 et uniforme 0,063 / 0,000 / 0,000 ; à 100 %, le glouton passe de 1,000 (n = 12 et 24) à 0,000 (n = 48).
3. Comparaison des deux familles : `correlee` (valeur = poids + 10) est plus facile pour les cibles moyennes : à 70 %, les trois méthodes valent 1,000 pour toutes les tailles, et à 90 % le glouton vaut 1,000. Explication probable : la densité vaut 1 + 10/w, donc les objets légers ont la plus forte densité, le glouton en prend beaucoup et chacun apporte un bonus de 10. À 100 %, aucune méthode ne dépasse 0,057 dans `correlee`, alors que dans `independante` le glouton atteint l'optimum pour n = 12 et 24.
4. Effet de la taille, conclusion : il n'est pas monotone et dépend de la famille, de la cible et de la méthode (softmax à 70 % en `independante` : il monte avec n ; à 90 % : il baisse). Limite : il n'y a qu'une instance par taille, donc l'effet de n est mélangé avec celui de l'instance.
5. Comment interpréter un taux mesuré de 0 % : l'optimum est fourni dans chaque fichier, donc une solution à 100 % existe. Un taux de 0 % signifie que ce réglage ne l'a pas trouvée avec ce budget (900 tentatives), pas qu'elle est impossible. Pour le glouton, 0 signifie que son unique séquence de choix échoue ; un autre réglage peut réussir (en `correlee_24` à 100 %, le softmax atteint 0,057 alors que le glouton est à 0).

---

## 5. Lien avec l'IA

Le tirage softmax avec température (calcul des probabilités, cumul, tirage d'un seul u) serait réutilisable tel quel pour choisir le prochain token d'un modèle de langage. Les scores ne seraient plus des densités calculées à la main mais les sorties brutes du réseau de neurones (les logits) pour chaque token possible.

---

## 6. Conclusion

Aucune stratégie n'est la meilleure partout : cela dépend de l'instance.
- Sur `compromis_10`, le softmax à T = 0,15 trouve une solution le plus souvent (503/900 ≈ 0,559), devant T = 0,30 (0,433), T = 0,05 (0,379), T = 0,70 (0,134), T = 2 (0,047), l'uniforme (20/900 ≈ 0,022) et le glouton (0/900). Les deux extrêmes échouent : le glouton retombe toujours dans le piège A, l'uniforme se noie dans les objets inutiles. Le meilleur est un compromis entre exploiter le score et garder de l'exploration.
- Sur `qualite_6`, le choix de la qualité compte autant que celui du tirage : la densité donne 900/900, la valeur 0/900, l'uniforme ≈ 0,839.
- Sur les instances à 12, 24 et 48 objets, le glouton par densité réussit à 70 % et 90 % de l'optimum sur toutes les `independante` et `correlee` (taux 1,000), alors que l'uniforme tombe à 0 dès 90 % (`independante` n ≥ 24). À 100 % de l'optimum, le glouton réussit seulement en `independante` n = 12 et 24 ; sur les autres instances, seuls l'uniforme et le softmax obtiennent un peu de succès (au plus 0,057), par exemple 0,057 pour le softmax en `correlee_24`.
- Le glouton n'ayant aucun hasard, son résultat est 0 ou 1 : il est excellent quand sa séquence de choix est la bonne et inutile sinon. Le tirage pondéré, lui, est plus robuste quand le glouton se fait piéger.
- Limites : une seule instance par taille et par famille, trois graines, et T = 0,15 fixé pour l'approfondissement sans l'avoir optimisé instance par instance.

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| Fy, Ando, Jeriniaina, Njara | Claude (Anthropic), Claude Sonnet 5.5 | Comprendre le sujet, optimisation du code, expliquer les résultats | `src/sac.py`, `experiences/exp_controle.py`, `exp_compromis10.py` |


### Principales invites (prompts)

Membre : RAKOTO ANTOINE Njara Tinasoa.

1. « explique moi un peu le but de ce sujet » (énoncé PDF joint)
2. « explique un peu le fonctionement de la fonction Solveur_budget »
2. « Pourquoi le nombre de tirage est de 100.000 » (pour comprendre la Q6a)
7. « on continue la fonction facultatif » (approfondissement)

Lien de partage de la conversation : …

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Partie 1 (`valider`, `tentative`, `solveur_budget`) | Code proposé, vérifié par exécution (taux ≈ 2/3, INCONNU sur `impossible_3`) | `choisir` remplacé par la version à un seul `rng.random()` (exigence du sujet) | … |
| Partie 2 (`qualites`, `normaliser`, softmax) | Fonctions `qualites` et `normaliser` | `choisir` : erreur d'indentation corrigée après vérification | Première hypothèse de l'IA sur le bug (`cumul = 0.0`), fausse |
| Partie 3 | Scripts d'expériences, CSV et courbe générés par l'exécution | Chargement des instances JSON adapté à nos fichiers |

### Comment nous avons vérifié

Calculs à la main (question 1, question 5, prédictions 2/3, 5/6 et 2,5 %), comparaison avec les mesures, vérification du tirage pondéré sur une liste fixe (100 000 tirages), et comparaison de la théorie (≈ 0,565 à T = 0,15) avec la mesure (0,559). Erreurs ou limites repérées dans les réponses de l'IA : (1) lors du bug du softmax, la première hypothèse de l'IA (le `cumul = 0.0` mal placé) était fausse ; la vraie cause était le `return candidats[-1]` indenté dans la boucle `for`. (2) L'IA avait écrit que « à 100 %, presque tout est à 0 » dans l'approfondissement : le tableau montre que le glouton atteint 1,000 sur `independante_12` et `independante_24`, ce qui a été corrigé dans la section 4.

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| RAKOTO ANTOINE Njara Tinasoa | Partie 3 et Approfondissement du projet ainsi que la conception de l'alogorithme et l'architecture du projet |
| MIISAHERIVELO Nithael Fy Jegi | Partie 2A du projet |
| RAZAFIMANDIMBY Jeriniaina | Partie 1 du porjet |
| RAKOTONIRINA Ando Fanambinantsoa | Partie 2B du projet |

---

## 9. Autres aides

Documentation Python (`random`, `math`, `json`, `csv`, `matplotlib`).

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| MIISAHERIVELO Nithael Fy Jegi | 2/12/26 |
| RAZAFIMANDIMBY Jeriniaina | 2/12/26 |
| RAKOTO ANTOINE Njara Tinasoa | 2/12/26 |
| RAKOTONIRINA Ando Fanambinantsoa | 2/12/26 |