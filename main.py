import SudokuDisplay
import SudokuBoard
import SudokuSolver
import SudokuTest
import argparse




if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description="Un solver de sudoku")
    parser.add_argument("-t","--test", action="store_true", help="mode test")
    parser.add_argument("-v","--verbose", action="store_true", help="mode ajoute les grilles de fin au test")

    args = parser.parse_args()
    
    if(args.test):
        tester = SudokuTest.SudokuTest()
        tester.run_tests(args.verbose)
    else :
        board =  [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]
        sudoku = SudokuDisplay.SudokuDisplay(SudokuBoard.SudokuBoard(board), SudokuSolver.SudokuSolver())
        sudoku.display()
    
    