import SudokuBoard
from tkinter import *
class SudokuDisplay:
    def __init__(self, sudoku):
        self.sudoku = sudoku
        self.root = Tk()
        
    def display(self):
        for i in range(self.sudoku.size):
            for j in range(self.sudoku.size):
                value = self.sudoku.board[i][j]
                entry = Entry(self.root, width=2, font=('Arial', 18), justify='center')
                entry.grid(row=i, column=j, padx=0, pady=0)
                    
                if (i + 1) % self.sudoku.subgrid_size == 0 and i != self.sudoku.size - 1:
                    entry.grid(pady=(0, 10))
                if (j + 1) % self.sudoku.subgrid_size == 0 and j != self.sudoku.size - 1:
                    entry.grid(padx=(0, 10))
                    
                
                if value != 0:
                    entry.insert(0, str(value))
                    entry.config(state='disabled')
        check_button = Button(self.root, text="Check", command=self.check_board)
        check_button.grid(row=self.sudoku.size, column=0, columnspan=self.sudoku.size, pady=10) 
        solve_button = Button(self.root, text="Solve", command=self.solve_board)
        solve_button.grid(row=self.sudoku.size + 1, column=0, columnspan=self.sudoku.size, pady=10)
        self.root.mainloop()

        
    def enter_all_values(self):
        for i in range(self.sudoku.size):
            for j in range(self.sudoku.size):
                entry = self.root.grid_slaves(row=i, column=j)[0]
                value = entry.get()
                if value.isdigit():
                    self.sudoku.enter_value(i, j, int(value))
                else:
                    self.sudoku.enter_value(i, j, 0)
        

    def check_board(self):
        self.enter_all_values()
        if self.sudoku.is_board_solved():
            display_message = Label(self.root, text="Congratulations! You have solved the Sudoku puzzle.", fg="green", font=('Arial', 14))
            display_message.grid(row=self.sudoku.size + 1, column=0, columnspan=self.sudoku.size, pady=10)
        else:
            display_message = Label(self.root, text="The board is not yet solved.", fg="red", font=('Arial', 14))
            display_message.grid(row=self.sudoku.size + 1, column=0, columnspan=self.sudoku.size, pady=10)
            print("The board is not yet solved.")
            
    def solve_board(self):
        self.enter_all_values()
        if self.sudoku.solve():
            for i in range(self.sudoku.size):
                for j in range(self.sudoku.size):
                    entry = self.root.grid_slaves(row=i, column=j)[0]
                    entry.config(state='normal')
                    entry.delete(0, END)
                    entry.insert(0, str(self.sudoku.board[i][j]))
                    entry.config(state='disabled')
            display_message = Label(self.root, text="The Sudoku puzzle has been solved.", fg="green", font=('Arial', 14))
            display_message.grid(row=self.sudoku.size + 1, column=0, columnspan=self.sudoku.size, pady=10)
        else:
            display_message = Label(self.root, text="The Sudoku puzzle cannot be solved.", fg="red", font=('Arial', 14))
            display_message.grid(row=self.sudoku.size + 1, column=0, columnspan=self.sudoku.size, pady=10)
