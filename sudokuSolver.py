import tkinter as tk

# ---------------- SUDOKU SOLVER LOGIC ---------------- #

def find_empty(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None

def is_valid(grid, row, col, num):
    for i in range(9):
        if grid[row][i] == num or grid[i][col] == num:
            return False

    start_row, start_col = (row//3)*3, (col//3)*3
    for i in range(3):
        for j in range(3):
            if grid[start_row+i][start_col+j] == num:
                return False
    return True

def solve_sudoku(grid):
    empty = find_empty(grid)
    if not empty:
        return True

    r, c = empty
    for num in range(1,10):
        if is_valid(grid, r, c, num):
            grid[r][c] = num
            if solve_sudoku(grid):
                return True
            grid[r][c] = 0
    return False


# ---------------- GUI ---------------- #

class SudokuGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sudoku Solver Pro")
        master.configure(bg="#0f1226")
        master.resizable(False, False)

        container = tk.Frame(master, bg="#0f1226")
        container.pack(padx=20, pady=20)

        tk.Label(container,
                 text="🧩 Sudoku Solver",
                 font=("Segoe UI", 24, "bold"),
                 fg="white",
                 bg="#0f1226").pack(pady=(0,10))

        self.status = tk.Label(container,
                               text="Enter puzzle and press Solve",
                               font=("Segoe UI", 11),
                               fg="#b0b3c7",
                               bg="#0f1226")
        self.status.pack(pady=(0,15))

        board_frame = tk.Frame(container, bg="#0f1226")
        board_frame.pack()

        self.cells = []

        for i in range(9):
            row_cells = []
            for j in range(9):

                cell_var = tk.StringVar()

                cell = tk.Entry(
                    board_frame,
                    textvariable=cell_var,
                    font=("Segoe UI", 16, "bold"),
                    justify="center",
                    width=2,
                    bd=0,
                    bg="#2a2f55",
                    fg="white",
                    insertbackground="white"
                )

                top = 4 if i % 3 == 0 else 1
                left = 4 if j % 3 == 0 else 1
                bottom = 4 if i == 8 else 1
                right = 4 if j == 8 else 1

                cell.grid(row=i, column=j,
                          ipadx=8, ipady=10,
                          padx=(left, right),
                          pady=(top, bottom))

                cell.bind("<Enter>", lambda e, c=cell: c.configure(bg="#3b4170"))
                cell.bind("<Leave>", lambda e, c=cell: c.configure(bg="#2a2f55"))
                cell.bind("<FocusIn>", lambda e, c=cell: c.configure(bg="#454c8c"))
                cell.bind("<FocusOut>", lambda e, c=cell: c.configure(bg="#2a2f55"))

                cell.configure(validate="key",
                               validatecommand=(master.register(self.validate_input), "%S"))

                row_cells.append(cell_var)
            self.cells.append(row_cells)

        btn_frame = tk.Frame(container, bg="#0f1226")
        btn_frame.pack(pady=20)

        tk.Button(btn_frame,
                  text="Solve",
                  command=self.solve_and_display,
                  font=("Segoe UI", 12, "bold"),
                  bg="#6c63ff",
                  fg="white",
                  activebackground="#8b85ff",
                  bd=0,
                  padx=25,
                  pady=8,
                  cursor="hand2").grid(row=0, column=0, padx=10)

        tk.Button(btn_frame,
                  text="Clear",
                  command=self.clear_grid,
                  font=("Segoe UI", 12, "bold"),
                  bg="#ff5c5c",
                  fg="white",
                  activebackground="#ff7a7a",
                  bd=0,
                  padx=25,
                  pady=8,
                  cursor="hand2").grid(row=0, column=1, padx=10)

        master.update_idletasks()
        master.geometry(f"{master.winfo_reqwidth()}x{master.winfo_reqheight()}")

    def validate_input(self, text):
        return text.isdigit() and text != "0" or text == ""

    def get_grid_from_gui(self):
        grid = []
        for i in range(9):
            row = []
            for j in range(9):
                value = self.cells[i][j].get()
                row.append(int(value) if value.isdigit() else 0)
            grid.append(row)
        return grid

    def display_grid_on_gui(self, grid):
        for i in range(9):
            for j in range(9):
                self.cells[i][j].set(str(grid[i][j]))

    def solve_and_display(self):
        grid_to_solve = self.get_grid_from_gui()

        for r in range(9):
            for c in range(9):
                num = grid_to_solve[r][c]
                if num != 0:
                    temp = [row[:] for row in grid_to_solve]
                    temp[r][c] = 0
                    if not is_valid(temp, r, c, num):
                        self.status.config(text="Invalid puzzle!", fg="#ff6b6b")
                        return

        if solve_sudoku(grid_to_solve):
            self.display_grid_on_gui(grid_to_solve)
            self.status.config(text="Solved Successfully 🎉", fg="#7CFC00")
        else:
            self.status.config(text="No solution exists", fg="#ff6b6b")

    def clear_grid(self):
        for i in range(9):
            for j in range(9):
                self.cells[i][j].set("")
        self.status.config(text="Board cleared", fg="#b0b3c7")


# ---------------- START APP ---------------- #
if __name__ == "__main__":
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()

