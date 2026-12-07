# =========================================================
# Course: Parallel and Distributed Computing
# File: virtualTopology.py (Chapter 04 - MPI)
#
# Original: the processes were arranged in a grid and each
#           process printed its row, column and 4 neighbours.
#           It used numpy only to calculate a square root.
#
# Modified: Classroom seats example (4 processes).
#   - The 4 processes are STUDENTS sitting in a 2 x 2 grid.
#   - Each student finds his/her row, column and the student
#     sitting up, down, left and right.
#   - CHANGED: math.sqrt() replaces numpy, and the output is
#     shorter (one line per student).
#
# Main idea: a virtual topology arranges processes in a grid,
# so each process knows its neighbours. periods=True means the
# grid wraps around (the last seat is next to the first seat).
# =========================================================
from mpi4py import MPI          # MPI tools for Python
import math                     # CHANGED: used instead of numpy

comm = MPI.COMM_WORLD           # the group of all processes
rank = comm.rank                # this student's number
size = comm.size                # total number of students

# Calculate the grid shape. For 4 processes: 2 rows x 2 columns.
rows = int(math.sqrt(size))     # number of rows
columns = size // rows          # number of columns

if rank == 0:
    # Only one process prints the grid size
    print("Building a", rows, "x", columns, "classroom grid")

# Create the grid. periods=(True, True) makes it wrap around.
grid = comm.Create_cart((rows, columns), periods=(True, True), reorder=True)

# Find this student's row and column in the grid
my_row, my_column = grid.Get_coords(grid.rank)

# Shift(direction, steps) returns (source, destination).
# direction 0 = up/down (rows), direction 1 = left/right (columns).
up, down = grid.Shift(0, 1)         # students above and below
left, right = grid.Shift(1, 1)      # students on the left and right

# CHANGED: one short line per student
print("Student", rank, "| row", my_row, "column", my_column,
      "| up:", up, "down:", down, "left:", left, "right:", right)