import tkinter as tk   # Tkinter for GUI visualization
import time            # Time library used for delays in animation
# To visualize the step-by-step solution of the N-Queens problem
class NQueensVisualizer:
    def __init__(self, n):
        self.n = n  # Number of queens / board size
        self.window = tk.Tk()  # Create main application window
        self.window.title(f"{n}-Queens Problem Visualizer")  # Set window title
        # Define size for each chessboard cell
        self.cell_size = 60  
        # Create a canvas where the chessboard and queens will be drawn
        self.canvas = tk.Canvas(self.window, width=n * self.cell_size, height=n * self.cell_size)
        self.canvas.pack()
        # Initialize the board as an n x n grid filled with zeros (no queens placed)
        self.board = [[0] * n for _ in range(n)]
        # A flag to stop recursion once a solution is found
        self.solution_found = False
        # Start solving from the first column
        self.solve(0)
        # Keep the Tkinter window open
        self.window.mainloop()
    # To draw the chessboard and visualize queen placement
    def draw_board(self):
        # Clear the canvas before redrawing
        self.canvas.delete("all")
        # Loop through all rows and columns to draw the grid
        for i in range(self.n):
            for j in range(self.n):
                # Alternate colors for chessboard pattern
                color = "#f0d9b5" if (i + j) % 2 == 0 else "#b58863"
                # Draw a rectangle for each cell
                self.canvas.create_rectangle(
                    j * self.cell_size, i * self.cell_size,
                    (j + 1) * self.cell_size, (i + 1) * self.cell_size,
                    fill=color, outline="black"
                )
                # If a queen is placed at this position, draw the queen symbol ♛
                if self.board[i][j] == 1:
                    self.canvas.create_text(
                        j * self.cell_size + self.cell_size / 2,
                        i * self.cell_size + self.cell_size / 2,
                        text="♛", font=("Arial", 28, "bold"), fill="red"
                    )
        # Update the Tkinter window to show the changes
        self.window.update()
        # Add a small delay to make the visualization observable
        time.sleep(0.4)
        #To check whether a queen can be safely placed at (row, col)
    def is_safe(self, row, col):
        # Check for queens in the same row (on the left side)
        for i in range(col):
            if self.board[row][i] == 1:
                return False
        # Check upper-left diagonal
        for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
            if self.board[i][j] == 1:
                return False
        # Check lower-left diagonal
        for i, j in zip(range(row, self.n), range(col, -1, -1)):
            if self.board[i][j] == 1:
                return False
        # If no conflicts are found, the position is safe
        return True
    #Recursive function to solve the N-Queens problem using backtracking
    def solve(self, col):
        # Base Case: If all queens are placed successfully
        if col >= self.n:
            self.draw_board()
            self.solution_found = True
            return True
        # Try placing queen in each row of the current column
        for i in range(self.n):
            if self.solution_found:  # Stop recursion once a solution is found
                return True
            # Check if placing the queen here is safe
            if self.is_safe(i, col):
                # Place the queen
                self.board[i][col] = 1
                self.draw_board()  # Visualize placement
                # Recurse for the next column
                if self.solve(col + 1):
                    return True
                # Backtrack: remove the queen if it leads to no solution
                self.board[i][col] = 0
                self.draw_board()  # Visualize removal
        # If queen cannot be placed in any row of this column
        return False

if __name__ == "__main__":
    # Ask user for the number of queens (and board size)
    n = int(input("Enter the number of queens: "))
    # Create an object of NQueensVisualizer to start visualization
    NQueensVisualizer(n)
