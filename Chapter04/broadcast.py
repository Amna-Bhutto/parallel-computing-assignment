# =========================================================
# Course: Parallel and Distributed Computing
# File: broadcast.py (Chapter 04 - MPI)
#
# Original: rank 0 held the number 100 and shared it with
#           all other processes using bcast().
#
# Modified: School announcement example.
#   - Rank 0 is the PRINCIPAL. He knows the exam date.
#   - All other ranks are STUDENTS. They do not know it yet.
#   - bcast() sends the same announcement to everyone.
#
# Main idea: broadcast = ONE process sends the SAME data to
# ALL other processes in a single call.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
rank = comm.Get_rank()          # this process's number

if rank == 0:
    # CHANGED: only the principal knows the announcement
    announcement = "Exam starts on 15 January"
else:
    # students know nothing yet
    announcement = None

# bcast() sends the value held by root (rank 0) to every process.
# After this line, ALL processes have the same announcement.
announcement = comm.bcast(announcement, root=0)

# Every process prints what it now knows
if rank == 0:
    print("Principal (rank 0) announced:", announcement)
else:
    print("Student (rank", rank, ") heard:", announcement)