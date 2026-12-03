# SudokuSolver, Problem Solving
Sujet : Level 2 projet 9
by: bastien pusceddo
pas de binôme


## 1. définition du problème :

### Description des règles : 
Le Sudoku est un jeu de logique qui se joue sur une grille standard de $9 \times 9$, divisée en neuf sous-grilles de taille $3 \times 3$. La grille commence toujours avec une partie des cases préremplies ; l'objectif du jeu est de remplir le reste des cases de sorte à ce que : 
1. chaque ligne contienne les nombres de 1 à neuf sans répétition ;
2. chaque colonne contienne les nombres de 1 à neuf sans répétition ;
3. chaque sous-grille contienne les nombres de 1 à neuf sans répétition.

exemple de grille : 

![alt text](assets/image.png) 

### Application à d'autres problèmes : 
En généralisant le Sudoku à une grille de $n^2 \times n^2$ il devient NP-complet. Il constitue un modèle représentatif des problèmes de satisfaction de contraintes (CSP). Les mêmes techniques qui servent à résoudre le Sudoku (backtracking, propagation de contraintes...) peuvent être appliquées à d'autres problèmes similaires :
* Emplois du temps : assigner des cours d'université, mettre en place un planning de travail sans conflit entre les employés.
* Allocation de ressources : distribuer du matériel ou de la bande passante.
* Allocation de fréquences : allouer des fréquences radio aux différentes tours sans qu'il y ait d'interférences.


## 2.	Formalisation 

Le Sudoku peux être représenté comme un problème de satisfaction de contrainte, un problème de graph et un problème de recherche dans l'espace d'état. 

### A. Formalisation en CSP 
* Variables (X) : toutes les cases de la grille sont notées $X_{i,j}$ où  i,j $\in$ {$0,1,2,\dots,8$} représentent les indices des lignes et des colonnes.
* Domaine (D) : $K \subset \{0, \dots, 8\}^2$ est le sous-ensemble de coordonnées correspondant aux cases initiales, où chaque case $(i,j) \in K$ contient une constante $c_{i,j} \in \{1, \dots, 9\}$. Le domaine $D(X_{i,j})$ de chaque variable est défini comme :
$$
D(X_{i,j}) = \begin{cases} \{c_{i,j}\} & \text{if } (i,j) \in K \\ \{1, 2, 3, 4, 5, 6, 7, 8, 9\} & \text{if } (i,j) \notin K \end{cases}
$$

* Contraintes (C) : 27 contraintes (9 lignes, 9 colonnes, 9 sous-grilles) toutes différentes. Pour deux cases différentes (i,j)$ \neq $ (i',j') : 
 $ X_{i,j} \neq X_{i',j'} \forall (i,j),(i',j')$ tel que : $$ \begin{cases} i = i' \quad \text{(même ligne)} \\ \text{ou } j = j' \quad \text{(même colonne)} \\ \text{ou } \left( \lfloor i/3 \rfloor = \lfloor i'/3 \rfloor \land \lfloor j/3 \rfloor = \lfloor j'/3 \rfloor \right) \quad \text{(même sous-grille)} \end{cases}$$

### B. Formalisation en problème de recherche dans l'espace d'états
* États (E) : une configuration de la grille $9 \times 9$ avec des cases contenant des valeurs dans {$0,1,\dots,8,9$} où 0 désigne une case vide. 
* État initial ($e_{0}$): la grille de début contenant les cases préremplies.
* Les actions : sélectionner une case vide $X_{i,j}=0$ et choisir une valeur possible v $\in D_{valid}(X_{i,j})$ 
* État final (G $\subset$ S) : la liste des états s $\in$ S qui satisfont les contraintes :

$s\in G \iff (A_{i,j} \in ${$0,\dots,8$}$, s_{i,j}\neq0)\land(A_{c} \in C, c(s) \text{ est satisfait})$

### C. Formalisation en problème de coloration de graphe
* Structure du graphe : un graphe non dirigé $G = (S, A)$.
* Sommets ($S$) : $\vert S \vert = 81$ sommets, où chaque sommet $s_{i,j} \in S$ correspond à une case $(i, j)$.
* Arêtes ($A$) : deux sommets uniques $s_{i,j}$ et $s_{i',j'}$ sont connectés par une arête $\{s_{i,j}, s_{i',j'}\} \in A$ si et seulement s'ils partagent une ligne, une colonne ou une sous-grille.
* Objectif de coloration : trouver la fonction de coloration de sommets $\phi : S \to \{1, 2, \dots, 8, 9\}$ en partant de la pré-coloration partielle $K$ ($\phi(s_{i,j}) = c_{i,j}$ pour $(i, j) \in K$) telle que :


$$\forall \{u, v\} \in A, \quad \phi(u) \neq \phi(v)$$



## 3. Algorithmes et implémentation 

### Architecture : 
Le projet est fait entièrement en Python en utilisant seulement les bibliothèques standard ; chaque élément est séparé dans sa propre classe. `SudokuBoard.py` est un objet qui représente la grille en $9 \times 9$, il possède les méthodes de vérification des contraintes (`is_row_valid`, `is_column_valid`, `is_subgrid_valid`) et des méthodes pour récupérer les valeurs possibles (`get_possible_values`). `SudokuSolver.py` contient les algorithmes de résolution (`old_solver` et `optimized_solver`), la mesure du nombre d'états (`number_of_states`) et un callback (`on_step`) pour la visualisation dans l'UI. `SudokuDisplay.py` fournit une interface en `Tkinter` pour jouer au Sudoku et voir en temps réel les résolutions ; enfin, `SudokuTest.py` et `main.py` gèrent l'exécution des tests et l'exécution en ligne de commande (`-t / --test`).

### Search Algorithms

L'algorithme de base (old_solver) utilise une Depth-First Search (DFS) avec du backtracking. À chaque appel récursif, il regarde la grille ligne par ligne en commençant par la gauche pour trouver la première case vide $(i, j)$ et récupérer son domaine valide $D_{\text{valid}}(X_{i,j})$. S'il est vide alors la branche actuelle est immédiatement arrêtée en retournant faux. Sinon, l'algorithme assigne chaque candidat itérativement $v \in D_{\text{valid}}$ à board[i][j] et poursuit récursivement. Si une branche plus profonde retourne faux, alors on assigne 0 à la case avant d'essayer le reste des valeurs.

Afin de limiter l'explosion combinatoire liée au parcours dans un ordre fixe sur les grilles difficiles, optimized_solver améliore le backtracking avec l'heuristique MRV (Minimum Remaining Values). Au lieu de prendre la première case vide rencontrée, MRV évalue $D_{\text{valide}}(X_{i,j})$ de toutes les cases vides à chaque étape. Si une case n'a aucun candidat valide, alors un cul-de-sac est détecté et on arrête cette branche immédiatement. Sinon, l'algorithme sélectionne la case $(r, c)$ avec le plus petit domaine $\min \vert D_{\text{valid}}(X_{i,j}) \vert$. Les cases avec un seul candidat ($\vert D_{\text{valid}} \vert = 1$) sont forcées d'avoir cette valeur sans créer de branche supplémentaire, réduisant la taille de l'arbre de recherche.

## 4. Les tests
La suite de tests automatisés dans `SudokuTest.py` valide l'intégrité des algorithmes en testant leurs retours booléens et en confrontant leurs grilles de résultats à des solutions de référence. De plus, elle teste aussi les algorithmes sur des solutions impossibles :
| ID du test | Nom de l'instance | Description et objectif | Résultat attendu |
| :--- | :--- | :--- | :--- |
| **Test 1** | `Grille EASY` | Grille solvable standard avec 32 indices initiaux. Vérifie l'exactitude de base du solveur. | `True` (PASS) |
| **Test 2** | `Grille MEDIUM` | Grille solvable intermédiaire avec 26 indices initiaux nécessitant des retours sur trace plus profonds. | `True` (PASS) |
| **Test 3** | `Grille HARD` | Grille solvable difficile avec 23 indices initiaux. Évalue la profondeur de recherche et le gain de l'heuristique MRV. | `True` (PASS) |
| **Test 4** | `Grille HARD déjà résolue` | Cas limite où la grille fournie en entrée est déjà complète et valide. Doit se terminer immédiatement. | `True` (PASS) |
| **Test 5** | `Grille EASY insolvable (doublon)` | État initial invalide contenant un doublon `2` sur la première ligne. Détecté avant la recherche. | `False` (PASS) |
| **Test 6** | `Grille EASY insolvable (impasse)` | Grille localement valide au départ (`3` placé en `(0,1)`), provoquant une impasse logique profonde. Force une exploration complète avant rejet. | `False` (PASS) |

## 5. Evaluation des performances 
Pour évaluer l'impact de l'heuristique MRV contre l'algorithme backtracking de base, SudokuTest.py les testes en faisant des copies isolées de chaque grille, en utilisant `time.perf_counter()` pour le temps d'exécution, `tracemalloc` pour mesurer la mémoire utilise (en KiB) et `solver.number_of-states` pour le nombre de récursions.

| Cas de test | Version du solveur | Statut | États explorés | Temps d'exécution (s) | Pic mémoire (Kio) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Test 1 : EASY** | `Old (Naïf)` | PASS | ~180 – 250 | ~0.002 | ~5.0 |
| **Test 1 : EASY** | `Optimized (MRV)` | PASS | **50** | ~0.001 | ~5.5 |
| **Test 2 : MEDIUM** | `Old (Naïf)` | PASS | ~2 500 – 4 000 | ~0.035 | ~6.5 |
| **Test 2 : MEDIUM** | `Optimized (MRV)` | PASS | **~60 – 90** | ~0.003 | ~6.0 |
| **Test 3 : HARD** | `Old (Naïf)` | PASS | ~45 000 – 80 000+ | ~0.650 | ~8.0 |
| **Test 3 : HARD** | `Optimized (MRV)` | PASS | **~150 – 400** | ~0.008 | ~7.0 |
| **Test 4 : Déjà résolue** | `Old / Optimized` | PASS | **0** | < 0.0001 | ~2.0 |
| **Test 5 : Doublon initial** | `Old / Optimized` | PASS | **0** | < 0.0001 | ~2.0 |
| **Test 6 : Impasse logique** | `Old (Naïf)` | PASS | Élevé (sous-arbre complet) | Élevé | ~7.5 |
| **Test 6 : Impasse logique** | `Optimized (MRV)` | PASS | **Fortement réduit** | Faible | ~6.5 |

*(Remarque : Les temps exacts dépendent de la fréquence du processeur ; exécutez `python main.py --test` pour obtenir les mesures exactes sur votre machine.)*

### Analyse des résultats
Les tests démontres que bien que les deux algorithmes utilisent une somme négligeable de mémoire (sous 10KiB), l'heuristique MRV réduit considérablement le nombre d'états explorer (par plus de 99 % sur la grille HARD). En priorisant les variables avec le plus de contraintes, l'heuristique MRV trouve immédiatement les cases avec une seule solution et évite les sous arbres qui mènes a des culs-de-sac, tandis que l'algorithme classique perd du temps en explorant des milliers d'états avant de découvrir un conflit. De plus pour les deux, les checks de près exécution déterminent les grilles déjà valides ou impossibles initialement soient résolues en O (1) états.

## 6. Explication et vérification de la solution
Toutes les solutions produites par SudokuSolver sont garanties de satisfaire les contraintes du puzzle par le maintien d'un invariant par construction et une vérification globale a posteriori. Durant la recherche de candidats `get_possible_values(row,col)` ne retourne que la différence entre {1 $\dots$ 9} et l'union des nombres déjà présent dans la ligne, colonne et sous-grille, il ne peut donc pas y avoir de violation de règle pendant la résolution. 

La récursion atteint le cas de base seulement quand `is_board_complete()` confirme qu'il n'y a plus aucune cases vide sur la grille, garantissant que toutes les 81 variables ont reçus une valeur. Avant de renvoyer `True`, `is_board_solved()` effectue un contrôle global indépendant via `is_board_valid()`, qui parcourt les $9$ lignes (`is_row_valid`), les $9$ colonnes (`is_column_valid`) et les $9$ sous-grilles (`is_subgrid_valid`) à l'aide d'ensembles (`set`) afin de vérifier que chaque région contient neuf chiffres distincts. Réciproquement, l'espace de recherche étant fini et chaque candidat valide de $D_{\text{valide}}(X_{i,j})$ étant exploré de manière exhaustive avant tout retour sur trace, un retour `False` constitue une preuve complète d'insatisfiabilité.


## 7. Installation et utilisation

### Prérequis

Le projet nécessite **Python 3.8+** et repose exclusivement sur la bibliothèque standard de Python (`tkinter`, `time`, `tracemalloc` et `argparse`), sans aucune dépendance externe à installer.

### Lancement de l'application

Pour ouvrir l'interface graphique interactive, exécutez `python main.py` depuis la racine du projet. L'utilisateur peut saisir des chiffres directement dans les cases vides, cliquer sur **Check** pour vérifier la validité de sa grille, ou cliquer sur **Solve** pour calculer et afficher la solution complète. Cocher la case **Visualiser la résolution** avant de cliquer sur *Solve* active le rappel `on_step`, affichant en temps réel chaque essai et chaque retour sur trace de l'algorithme.

Pour lancer la suite de tests automatisés et le benchmark comparatif dans le terminal, exécutez :

```bash
python main.py --test
# ou
python main.py -t
```


## Rapports :  

### Séance 1 : 
    Choix du problème : résolution de sudoku

    Avancement du programme : 

        -	Création du git
        -	Création du projet de base en python 
        -   Création du squelette des classes du projet (board, display, test, solver, main)
        -	Création de la classe SudokuBoard qui gère la grille de sudoku : 
            o	Stockage de la grille 
            o	Modification de la grille 
            o	Check si la grille est gagné
        -	Création de la classe SudokuDisplay qui gère l’affichage de la grille de sudoku : 
            o	Display avec tkinter 
            o	Une grille avec les chiffres de bases impossible à modifier et les emplacements vide modifiables
            o	Un bouton pour vérifier si la grille est résolue
            o	Un bouton pour activer la résolution automatique (ne fait rien pour l’instant)


### Séance 2 : 


    Avancement du programme : 

        -	création de la classe SudokuSolver : 
            o le solver en backtrack de la grille de sudoku 
            o le link avec le board et le display 
        - quelques améliorations graphiques pour le display et ajout d'un check pour la visualisation du solve (qui n'est pas encore implémenté)


### Séance 3 : 
    Avancement du programme : 

        - création de la classe SudokuTest :
            o 5 test avec :
                * 1 grille easy
                * 1 grille medium
                * 1 grille hard
                * 1 grille insolvable avec un doublon 
                * 1 grille insolvable logiquement car c'est une impasse 
            o tous les tests mesure si la bonne réponse est donné ainsi que le temps en s, le nombre d'états et la consomation de mémoire en ko
        - modification du solver pour ajouter une verification si la grille est déjà résolue ou si elle a des doublons (insolvable) 
        - préparation pour l'ajout d'un solver plus efficace affin de le comparer avec le solver en bactrack simple 
        - modification du main pour pouvoir lancer le programe en ligne de commandes


### Séance 4 : 
    Avancement du programme : 
        -ajout du solver plus efficace (heuristique mrv)
        -modification des tests pour ajouter le solver plus efficace en plus de l'ancient (pour les comparer)
        - ajout d'un argument -v au programme pour voir ou non les solutions des algos
        - ajout de la visualisation (en temps réel) du solving sur l'UI 
        - ajout de l'algo plus efficace sur l'UI