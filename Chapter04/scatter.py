# =========================================================
# Course: Parallel and Distributed Computing
# File: scatter.py (Chapter 04 - MPI)
#
# Original: rank 0 held a list of 10 numbers and scatter()
#           gave one number to each of 10 processes.
#
# Modified: Exam paper handout example (4 processes).
#   - Rank 0 is the TEACHER. She holds 4 different papers.
#   - scatter() gives ONE paper to each process.
#
# Main idea: scatter = ONE process splits a list and sends
# a DIFFERENT piece to each process. The list length must
# be equal to the number of processes.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
rank = comm.Get_rank()          # this process's number

if rank == 0:
    # CHANGED: the teacher holds 4 different papers (one per process)
    papers = ["Maths paper", "Physics paper", "Chemistry paper", "English paper"]
else:
    # the other processes have nothing yet
    papers = None

# scatter() takes item 0 for rank 0, item 1 for rank 1, and so on.
# Every process receives exactly ONE item in 'my_paper'.
my_paper = comm.scatter(papers, root=0)

# Every process prints the paper it received
print("Process", rank, "received:", my_paper)