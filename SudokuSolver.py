class SudokuSolver:
    def __init__(self):
        self.number_of_states = 0;

    def solve(self, sudoku_board, old_solver=False, on_step=None):
        if not sudoku_board.is_board_valid():
            return False
        if sudoku_board.is_board_solved():
            return True

        if old_solver:
            return self.old_solver(sudoku_board, depth=0, on_step=on_step)
        else:
            return self.optimized_solver(sudoku_board, depth=0, on_step=on_step)

    def old_solver(self, sudoku_board, depth=0, on_step=None):
        self.number_of_states += 1
        if sudoku_board.is_board_complete() and sudoku_board.is_board_solved():
            return True

        for i in range(sudoku_board.size):
            for j in range(sudoku_board.size):
                if sudoku_board[i][j] == 0:
                    possible_values = sudoku_board.get_possible_values(i, j)

                    if len(possible_values) == 0:
                        return False

                    for value in possible_values:
                        sudoku_board[i][j] = value
                        if on_step:
                            on_step(i, j, value)

                        if self.old_solver(sudoku_board, depth + 1, on_step):
                            return True

                        sudoku_board[i][j] = 0
                        if on_step:
                            on_step(i, j, 0) 

                    return False

        return False
    
    def optimized_solver(self, sudoku_board, depth=0, on_step=None): 
        self.number_of_states+=1;
        
        best_cell = None
        best_candidates = None
        min_len = sudoku_board.size + 1
        
        for i in range(sudoku_board.size):
            for j in range(sudoku_board.size):
                if sudoku_board[i][j] == 0:
                    possible_values = sudoku_board.get_possible_values(i, j)
                    num_candidats= len(possible_values)
                    if len(possible_values) == 0:
                        return False
                    
                    if num_candidats<min_len:
                        min_len=num_candidats
                        best_cell=(i,j)
                        best_candidates=possible_values
                        if min_len == 1 :
                            break
            if min_len==1:
                break
        
        if best_cell is None:
            return True
        row, col = best_cell
        
        for value in best_candidates:
            sudoku_board[row][col] = value
            if on_step:
                on_step(i, j, value)

            if self.optimized_solver(sudoku_board, depth + 1,on_step):
                return True

            sudoku_board[row][col] = 0
            if on_step:
                on_step(i, j, 0)

        return False
        
        
        
    def extract_number_of_states(self):
        number_of_states = self.number_of_states 
        self.number_of_states = 0
        return number_of_states
    


