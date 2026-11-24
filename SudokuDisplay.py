import time

import SudokuBoard
from tkinter import *

import SudokuSolver

class SudokuDisplay:
    def __init__(self, sudoku, solver):
        self.sudoku = sudoku
        self.root = Tk()
        self.root.title("Sudoku Solver")
        self.root.resizable(False, False)

        self.solver= solver
        self.visualize_var = BooleanVar(value=False)
        self.optimised_var = BooleanVar(value=False)
        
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
                    
                if i==0 : 
                    entry.grid(pady=(20,0))
                if i==8 : 
                    entry.grid(pady=(0,20))
                    
                if j==0 : 
                    entry.grid(padx=(20,0))
                if j==8 : 
                    entry.grid(padx=(0,20))
                    
                
                if value != 0:
                    entry.insert(0, str(value))
                    entry.config(state='disabled')
        controls_frame = Frame(self.root)
        controls_frame.grid(
            row=self.sudoku.size,
            column=0,
            columnspan=self.sudoku.size,
            pady=10,
        )

        self.check_button = Button(
            controls_frame, text="Check", width=10, command=self.check_board
        )
        self.check_button.grid(row=0, column=0, padx=10)

        self.solve_button = Button(
            controls_frame, text="Solve", width=10, command=self.solve_board
        )
        self.solve_button.grid(row=0, column=1, padx=10)
        
        self.edit_grid_button = Button(
                    controls_frame, text="Edit", width=10, command=self.edit_grid
                )
        self.edit_grid_button.grid(row=0, column=2, padx=10)
        
        self.save_grid_button = Button(
                            controls_frame, text="Save", width=10, command=self.save_new_grid
                        )
        self.save_grid_button.grid(row=1, column=2, padx=10)
        self.save_grid_button.grid_remove()
        
        self.visualize_check = Checkbutton(
        controls_frame,
        text="Visualiser la résolution",
        variable=self.visualize_var,
        )
        self.visualize_check.grid(
            row=1, column=0, columnspan=2, pady=(8, 0)
        )
        self.optimised_check = Checkbutton(
                controls_frame,
                text="utiliser l'algo optimisé",
                variable=self.optimised_var,
                )
        self.optimised_check.grid(
                    row=1, column=2, columnspan=2, pady=(8, 0)
                )
        

        self.message_label = Label(self.root, text="", font=("Arial", 12))
        self.message_label.grid(
            row=self.sudoku.size + 1,
            column=0,
            columnspan=self.sudoku.size,
            pady=(0, 15),
        )
        
        self.root.mainloop()

    
    def add_value_to_display(self, row, column, value):
        entry = self.root.grid_slaves(row=row, column=column)[0]
        assert (
            entry.cget("state") != "disabled"
        ), "you cannot edit the starting grid"

        entry.delete(0, END)
        if value != 0:
            entry.insert(0, str(value))
            entry.config(fg="blue")  

        
        self.root.update()
    
        time.sleep(0.01)
        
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
            self.message_label.config(
                            text="The Sudoku puzzle has been solved, congratulation !", fg="green"
                        )
        else:
            self.message_label.config(
                text="The Sudoku puzzle is not solved.", fg="red"
            )
            
    def solve_board(self):
        self.enter_all_values()

        callback = self.add_value_to_display if self.visualize_var.get() else None
        use_optimised= not self.optimised_var.get()

        if self.solver.solve(self.sudoku, old_solver=use_optimised, on_step=callback):
            for i in range(self.sudoku.size):
                for j in range(self.sudoku.size):
                    entry = self.root.grid_slaves(row=i, column=j)[0]
                    entry.config(state="normal")
                    entry.delete(0, END)
                    entry.insert(0, str(self.sudoku.board[i][j]))
                    entry.config(state="disabled")
            self.message_label.config(
                text="The Sudoku puzzle has been solved.", fg="green"
            )
        else:
            self.message_label.config(
                text="The Sudoku puzzle cannot be solved.", fg="red"
            )
    def edit_grid(self): 
        self.solve_button.config(state="disabled") 
        self.check_button.config(state="disabled")
        self.edit_grid_button.config(state="disabled")

        self.save_grid_button.grid()
        for i in range(self.sudoku.size):
            for j in range(self.sudoku.size):
                entry = self.root.grid_slaves(row=i, column=j)[0]
                entry.config(state='normal')
    
    def save_new_grid(self):
        for i in range(self.sudoku.size):
                    for j in range(self.sudoku.size):
                        entry = self.root.grid_slaves(row=i, column=j)[0]
                        value = entry.get()
                        if value.isdigit():
                            entry.config(state="disabled")
        
        self.enter_all_values()
        self.solve_button.config(state="normal") 
        self.check_button.config(state="normal")
        self.edit_grid_button.config(state="normal")
        
        self.save_grid_button.grid_remove()