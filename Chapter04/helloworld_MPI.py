# =========================================================
# Course: Parallel and Distributed Computing
# File: helloworld_MPI.py (Chapter 04 - MPI)
#
# Original: every process printed "hello world" with its rank.
#
# Modified: Airport check-in example.
#   - Each PROCESS is a check-in counter.
#   - The rank is the counter number (0, 1, 2, ...).
#   - Every counter also prints how many counters are open.
#
# Main idea: with MPI, one program is started several times.
# Each copy is a separate process with its own rank.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes started together
rank = comm.Get_rank()          # CHANGED: this process's number (counter number)
size = comm.Get_size()          # CHANGED: total number of processes (open counters)

# Every process runs this line, so each one prints its own message
print("Check-in counter", rank, "is open (total counters:", size, ")")