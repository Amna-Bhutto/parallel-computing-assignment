# =========================================================
# Course: Parallel and Distributed Computing
# File: gather.py (Chapter 04 - MPI)
#
# Original: every process calculated (rank + 1) squared and
#           gather() collected all values on rank 0.
#
# Modified: Class test marks example (4 processes).
#   - Every process is a STUDENT with a test mark.
#   - Rank 0 is also the TEACHER. She collects all the marks
#     with gather() and calculates the class average.
#
# Main idea: gather = EVERY process sends one value and ONE
# process (the root) collects them all into a list.
# It is the opposite of scatter.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
size = comm.Get_size()          # total number of processes
rank = comm.Get_rank()          # this process's number

# CHANGED: each student's mark (rank 0 gets 70, rank 1 gets 80, ...)
mark = 70 + rank * 10

# gather() collects the 'mark' of every process into a list on rank 0.
# On the other ranks, the result is None.
all_marks = comm.gather(mark, root=0)

if rank == 0:
    print("Teacher (rank 0) is collecting the marks...")
    # Print the mark that came from every student
    for i in range(size):
        print("  Mark received from process", i, "=", all_marks[i])

    # CHANGED: new calculation, the class average
    average = sum(all_marks) / size
    print("Class average =", average)