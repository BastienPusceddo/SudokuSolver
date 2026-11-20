# SudokuSolver
by: bastien pusceddo


pas de binôme
## 1.	Problème définition :

    On veut créer un programme permettant de résoudre une grille de Sudoku classique. 

## 2.	Formalisation 

    Le Sudoku est composé d’une grille de taille 9\*9 avec des sous sections de taille 3\*3. 

    Le Joueur doit remplir la grille avec des chiffres de 1 à 9. 

    Il ne doit pas y avoir de doublons (deux même chiffre) dans les colonnes, les lignes et les sous-sections.


    Il doit y avoir un certain nombre de chiffres déjà présent sur la grille de sudoku au début du puzzle. Plus il y en a mois la grille est difficile.

    exemple de grille : 

    ![alt text](assets/image.png) 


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
