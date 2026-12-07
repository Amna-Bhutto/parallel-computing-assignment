# =========================================================
# Course: Parallel and Distributed Computing
# File: deadLockProblems.py (Chapter 04 - MPI)
#
# Original: rank 1 and rank 5 exchanged messages. Rank 1
#           received first and then sent. Rank 5 sent first
#           and then received (6 processes needed).
#
# Modified: Swapping notes example (2 processes).
#   - Rank 0 (Ali) SENDS his notes first, then receives.
#   - Rank 1 (Sara) RECEIVES first, then sends her notes.
#
# Main idea: the two sides must use opposite orders.
# If BOTH called recv() first, both would wait forever
# for each other. That is called a DEADLOCK.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
rank = comm.rank                # this process's number
print("My rank is:", rank)      # every process prints its own rank

# --- Rank 0 (Ali): sends first, then receives ---
if rank == 0:
    notes_to_send = "Maths notes"                # CHANGED: Ali's notes
    other = 1                                    # the partner is rank 1

    comm.send(notes_to_send, dest=other)         # step 1: send to Sara
    notes_received = comm.recv(source=other)     # step 2: wait for Sara's notes

    print("Ali sent", notes_to_send, "to process", other)
    print("Ali received:", notes_received)

# --- Rank 1 (Sara): receives first, then sends ---
if rank == 1:
    notes_to_send = "Physics notes"              # CHANGED: Sara's notes
    other = 0                                    # the partner is rank 0

    notes_received = comm.recv(source=other)     # step 1: wait for Ali's notes
    comm.send(notes_to_send, dest=other)         # step 2: send to Ali

    print("Sara sent", notes_to_send, "to process", other)
    print("Sara received:", notes_received)