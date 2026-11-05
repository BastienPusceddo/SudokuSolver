class SudokuBoard : 
    
    
    def __init__(self, board):
        self.board = board
        assert len(board)%3 == 0, "Board size must be a multiple of 3"
        self.size = len(board)
        self.subgrid_size = int(self.size ** 0.5)
    
    
    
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
        return self.is_board_complete() and self.is_board_valid()
    
    def enter_value(self, row, col, value):
        assert 0 <= row < self.size and 0 <= col < self.size, "Row or column index out of bounds"
        assert 0 <= value <= self.size, "Value must be between 0 and board size"
        self.board[row][col] = value
        
    def solve(self):
        #TODO
        pass 