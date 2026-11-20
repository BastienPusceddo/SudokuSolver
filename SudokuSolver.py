class SudokuSolver:

    def solve(self, sudoku_board, depth=0):
        if sudoku_board.is_board_complete() and sudoku_board.is_board_solved():
            print("Solution trouvée !")
            return True

        for i in range(sudoku_board.size):
            for j in range(sudoku_board.size):
                if sudoku_board[i][j] == 0:
                    possible_values = sudoku_board.get_possible_values(i, j)

                    if len(possible_values) == 0:
                        return False

                    for value in possible_values:
                        sudoku_board[i][j] = value

                        if self.solve(sudoku_board, depth + 1):
                            return True

                        sudoku_board[i][j] = 0

                    return False

        return False


