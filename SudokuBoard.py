class SudokuBoard : 
    
    
    def __init__(self, board):
        self.board = board
        assert len(board)== 9 , "Board must be 9x9"
        for i in range(9):
            assert len(board[i])== 9 , "Board must be 9x9"
        self.size = len(board)
        self.subgrid_size = 3
    
    
    def __getitem__(self, row):
        return self.board[row]
         
    def generate_board(self, size, difficulty):
        assert difficulty > 0, "Difficulty must be a positive number"
        self.board = [[0 for _ in range(size)] for _ in range(size)]
        #TODO
        pass # implement later if i have the time
    
    
    
    def is_column_valid(self, col):
        assert 0 <= col < self.size, "Column index out of bounds"
        seen = set()
        for row in range(self.size):
            num = self.board[row][col]
            if num != 0:
                if num in seen:
                    return False
                seen.add(num)
        return True
        
    
    def is_row_valid(self, row):
        assert 0 <= row < self.size, "Row index out of bounds"
        seen = set()
        for col in range(self.size):
            num = self.board[row][col]
            if num != 0:
                if num in seen:
                    return False
                seen.add(num)
        return True
    
    def is_subgrid_valid(self, row, col):
        assert 0 <= row < self.size and 0 <= col < self.size, "Row or column index out of bounds"
        seen = set()
        for r in range(row, row + self.subgrid_size):
            for c in range(col, col + self.subgrid_size):
                num = self.board[r][c]
                if num != 0:
                    if num in seen:
                        return False
                    seen.add(num)
        return True 
    
    
    def is_board_valid(self):
        for i in range(self.size):
            if not self.is_row_valid(i) or not self.is_column_valid(i):
                return False
        for r in range(0, self.size, self.subgrid_size):
            for c in range(0, self.size, self.subgrid_size):
                if not self.is_subgrid_valid(r, c):
                    return False
        return True 
    
 
    
    def is_board_complete(self):
        for row in self.board:
            if 0 in row:
                return False
        return True
    
    def is_board_solved(self):
        if not self.is_board_complete():
            return False
        return self.is_board_valid()
    
    def enter_value(self, row, col, value):
        assert 0 <= row < self.size and 0 <= col < self.size, "Row or column index out of bounds"
        assert 0 <= value <= self.size, "Value must be between 0 and board size"
        self.board[row][col] = value
    
    def get_row_values(self, row):
        assert 0 <= row < self.size, "Row index out of bounds"
        seeen = set()
        for i in self.board[row]:
            if i != 0:
                seeen.add(i)
        return seeen
    
    def get_column_values(self, col):
        assert 0 <= col < self.size, "Column index out of bounds"
        seen = set()
        for i in range(self.size):
            if self.board[i][col] != 0:
                seen.add(self.board[i][col])
        return seen
    
    def get_subgrid_values(self, row, col):
        assert 0 <= row < self.size and 0 <= col < self.size, "Row or column index out of bounds"
        seen = set()
        start_row = (row // self.subgrid_size) * self.subgrid_size
        start_col = (col // self.subgrid_size) * self.subgrid_size
        for r in range(start_row, start_row + self.subgrid_size):
            for c in range(start_col, start_col + self.subgrid_size):
                if self.board[r][c] != 0:
                    seen.add(self.board[r][c])
        return seen
    
    def get_possible_values(self, row, col):
        assert 0 <= row < self.size and 0 <= col < self.size, "Row or column index out of bounds"
        row_values = self.get_row_values(row)
        col_values = self.get_column_values(col)
        subgrid_values = self.get_subgrid_values(row, col)
        all_values = set(range(1, self.size + 1))
        possible_values = all_values - row_values - col_values - subgrid_values
        return possible_values
   
        
        
    def print_board(self): 
        
        for i in range(self.size): 
            print(self.board[i]) 
            
            
    def print_import_board(self, board): 
            if board == None : 
                return ""
            for i in range(len(board)): 
                print(board[i]) 
        
        