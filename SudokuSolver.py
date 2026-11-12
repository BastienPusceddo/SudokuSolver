class SudokuSolver:

    def __init__(self, sudoku_board):
        self.sudoku_board = sudoku_board

    def solve(self, sudoku_grid, depth=0):
        # Si la grille est complète et valide, c'est gagné
        if sudoku_grid.is_board_complete() and sudoku_grid.is_board_solved():
            print("Solution trouvée !")
            return True

        for i in range(sudoku_grid.size):
            for j in range(sudoku_grid.size):
                if sudoku_grid[i][j] == 0:
                    possible_values = sudoku_grid.get_possible_values(i, j)

                    if len(possible_values) == 0:
                        return False

                    for value in possible_values:
                        sudoku_grid[i][j] = value

                        if self.solve(sudoku_grid, depth + 1):
                            return True

                        sudoku_grid[i][j] = 0

                    return False

        return False


