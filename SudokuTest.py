


import time
import tracemalloc

import SudokuBoard
import SudokuSolver


class SudokuTest :
    
    def __init__(self):
        easy_grid = [
                [2, 0, 5, 0, 0, 9, 0, 0, 4],
                [0, 0, 0, 0, 0, 0, 3, 0, 7],
                [7, 0, 0, 8, 5, 6, 0, 1, 0],
                [4, 5, 0, 7, 0, 0, 0, 0, 0],
                [0, 0, 9, 0, 0, 0, 1, 0, 0],
                [0, 0, 0, 0, 0, 2, 0, 8, 5],
                [0, 2, 0, 4, 1, 8, 0, 0, 6],
                [6, 0, 8, 0, 0, 0, 0, 0, 0],
                [1, 0, 0, 2, 0, 0, 7, 0, 8],
            ]
        easy_solution = [
                [2, 1, 5, 3, 7, 9, 8, 6, 4],
                [9, 8, 6, 1, 2, 4, 3, 5, 7],
                [7, 3, 4, 8, 5, 6, 2, 1, 9],
                [4, 5, 2, 7, 8, 1, 6, 9, 3],
                [8, 6, 9, 5, 4, 3, 1, 7, 2],
                [3, 7, 1, 6, 9, 2, 4, 8, 5],
                [5, 2, 7, 4, 1, 8, 9, 3, 6],
                [6, 4, 8, 9, 3, 7, 5, 2, 1],
                [1, 9, 3, 2, 6, 5, 7, 4, 8],
            ]

        medium_grid = [
                [0, 0, 6, 0, 9, 0, 2, 0, 0],
                [0, 0, 0, 7, 0, 2, 0, 0, 0],
                [0, 9, 0, 5, 0, 8, 0, 7, 0],
                [9, 0, 0, 0, 3, 0, 0, 0, 6],
                [7, 5, 0, 0, 0, 0, 0, 1, 9],
                [1, 0, 0, 0, 4, 0, 0, 0, 5],
                [0, 1, 0, 3, 0, 9, 0, 8, 0],
                [0, 0, 0, 2, 0, 1, 0, 0, 0],
                [0, 0, 9, 0, 8, 0, 1, 0, 0],
            ]
        medium_solution = [
                [8, 7, 6, 4, 9, 3, 2, 5, 1],
                [3, 4, 5, 7, 1, 2, 9, 6, 8],
                [2, 9, 1, 5, 6, 8, 4, 7, 3],
                [9, 8, 2, 1, 3, 5, 7, 4, 6],
                [7, 5, 4, 8, 2, 6, 3, 1, 9],
                [1, 6, 3, 9, 4, 7, 8, 2, 5],
                [4, 1, 7, 3, 5, 9, 6, 8, 2],
                [6, 3, 8, 2, 7, 1, 5, 9, 4],
                [5, 2, 9, 6, 8, 4, 1, 3, 7],
            ]

        hard_grid = [
                [0, 0, 0, 8, 0, 0, 0, 0, 0],
                [7, 8, 9, 0, 1, 0, 0, 0, 6],
                [0, 0, 0, 0, 0, 6, 1, 0, 0],
                [0, 0, 7, 0, 0, 0, 0, 5, 0],
                [5, 0, 8, 7, 0, 9, 3, 0, 4],
                [0, 4, 0, 0, 0, 0, 2, 0, 0],
                [0, 0, 3, 2, 0, 0, 0, 0, 0],
                [8, 0, 0, 0, 7, 0, 4, 3, 9],
                [0, 0, 0, 0, 0, 1, 0, 0, 0],
            ]
        hard_solution = [
                [1, 6, 5, 8, 4, 7, 9, 2, 3],
                [7, 8, 9, 3, 1, 2, 5, 4, 6],
                [4, 3, 2, 5, 9, 6, 1, 7, 8],
                [2, 9, 7, 4, 6, 3, 8, 5, 1],
                [5, 1, 8, 7, 2, 9, 3, 6, 4],
                [3, 4, 6, 1, 5, 8, 2, 9, 7],
                [9, 7, 3, 2, 8, 4, 6, 1, 5],
                [8, 2, 1, 6, 7, 5, 4, 3, 9],
                [6, 5, 4, 9, 3, 1, 7, 8, 2],
            ]

            #  la grille easy avec un doublon (2) sur la deuxième case donc insolvable
        unsolvable_easy = [row[:] for row in easy_grid]
        unsolvable_easy[0][1] = 2

            # Grille insolvable créée en mettant un 3 en (0,1) de la grille easy semble solvable mais 
            # ne l'est pas
        deadend_easy = [row[:] for row in easy_grid]
        deadend_easy[0][1] = 3

        self.tests = [
                {
                    "name": "Test 1 : Grille EASY",
                    "grid": easy_grid,
                    "solution": easy_solution,
                    "expected": True,
                },
                {
                    "name": "Test 2 : Grille MEDIUM",
                    "grid": medium_grid,
                    "solution": medium_solution,
                    "expected": True,
                },
                {
                    "name": "Test 3 : Grille HARD",
                    "grid": hard_grid,
                    "solution": hard_solution,
                    "expected": True,
                },
                {
                    "name": "Test 4 : Grille HARD déjà résolue",
                    "grid": hard_solution,
                    "solution": hard_solution,
                    "expected": True,
                },
                {
                    "name": "Test 5 : Grille EASY insolvable (doublon)",
                    "grid": unsolvable_easy,
                    "solution": None,
                    "expected": False,
                },
                {
                    "name": "Test 6 : Grille EASY insolvable (impasse)",
                    "grid": deadend_easy,
                    "solution": None,
                    "expected": False,
                },
            ]
    def run_tests(self, verbose=False):
        header = f"{'Nom du Test':<42} | {'Solveur':<10} | {'Resultat':<8} | {'Temps (s)':<10} | {'Memoire (Ko)':<12} | {'Etats':<10}"
        print(header)
        print("-" * len(header))

        solver = SudokuSolver.SudokuSolver()
        solvers_to_test = [("Old", True), ("Optimized", False)]

        for test in self.tests:
            for solver_name, use_old in solvers_to_test:
                grid_copy = [row[:] for row in test["grid"]]
                sudoku = SudokuBoard.SudokuBoard(grid_copy)

                tracemalloc.start()
                start_time = time.perf_counter()

                result = solver.solve(sudoku, old_solver=use_old)

                end_time = time.perf_counter()
                _, peak_mem = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                duration = end_time - start_time
                peak_mem_kb = peak_mem / 1024
                states = solver.extract_number_of_states()

                is_correct = result == test["expected"]
                if test["expected"] and test["solution"] is not None:
                    is_correct = is_correct and (sudoku.board == test["solution"])

                status = "PASS" if is_correct else "FAIL"

                print(
                    f"{test['name']:<42} | {solver_name:<10} | {status:<8} | {duration:<10.5f} | {peak_mem_kb:<12.2f} | {states:<10}"
                )

                if verbose:
                    print("Solver ending board:")
                    sudoku.print_board()
                    print("Expected solution:")
                    sudoku.print_import_board(test["solution"])

            print("-" * len(header))
                
                
    
    
    