# =========================================================
# Course: Parallel and Distributed Computing
# File: reduction.py (Chapter 04 - MPI)
#
# Original: every process created a numpy array and Reduce()
#           added all the arrays together on rank 0. It used
#           numpy.int, which no longer exists in new NumPy.
#
# Modified: Shop branches example (4 processes).
#   - Every process is a SHOP BRANCH with its daily sales.
#   - Rank 0 is also the HEAD OFFICE. It uses reduce() to get
#     the total, the highest and the lowest sales.
#   - CHANGED: plain Python numbers and lowercase reduce(),
#     so numpy is not needed.
#
# Main idea: reduce = collect a value from EVERY process and
# combine them into ONE result (sum, max or min).
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
rank = comm.Get_rank()          # this process's number

# CHANGED: daily sales of this branch (rank 0 = 1000, rank 1 = 1500, ...)
sales = 1000 + rank * 500
print("Branch", rank, "sales:", sales)

# Combine the sales of ALL branches on rank 0 with different operations.
total = comm.reduce(sales, op=MPI.SUM, root=0)       # add all sales
highest = comm.reduce(sales, op=MPI.MAX, root=0)     # CHANGED: biggest sale
lowest = comm.reduce(sales, op=MPI.MIN, root=0)      # CHANGED: smallest sale

# Only the root (rank 0) receives the results; others get None.
if rank == 0:
    print("Head office: total sales =", total)
    print("Head office: highest branch sales =", highest)
    print("Head office: lowest branch sales =", lowest)