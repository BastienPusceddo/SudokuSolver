class SudokuSolver:
    def __init__(self):
        self.number_of_states = 0;

    def solve(self, sudoku_board, old_solver= False):
        
        
        if not sudoku_board.is_board_valid():
            return False
        if sudoku_board.is_board_solved():
            return True
        
        if(old_solver):
            return self.old_solver(sudoku_board)
        else : 
            return self.optimized_solver(sudoku_board)
    
    def old_solver(self, sudoku_board, depth=0):
        self.number_of_states+=1;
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

                        if self.old_solver(sudoku_board, depth + 1):
                            return True

                        sudoku_board[i][j] = 0

                    return False

        return False
    
    def optimized_solver(self, sudoku_board, depth=0): 
        #to research and implement 
        #TODO
        pass
    def extract_number_of_states(self):
        number_of_states = self.number_of_states 
        self.number_of_states = 0
        return number_of_states
    


