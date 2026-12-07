# =========================================================
# Course: Parallel and Distributed Computing
# File: pointToPointCommunication.py (Chapter 04 - MPI)
#
# Original: rank 0 sent a number to rank 4, and rank 1 sent
#           the text "hello" to rank 8 (9 processes needed).
#
# Modified: Mobile wallet example (4 processes).
#   - Rank 0 (Ali) sends Rs 5000 to rank 2 (Sara).
#   - Rank 1 (Ahmed) sends a text message to rank 3 (Fatima).
#   - Rank 2 and rank 3 receive what was sent to them.
#
# Main idea: send() sends data to ONE specific process.
# recv() waits until data arrives from a specific process.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
rank = comm.rank                # this process's number
print("My rank is:", rank)      # every process prints its own rank

# --- Rank 0 (Ali): sends money to rank 2 ---
if rank == 0:
    amount = 5000                                # CHANGED: the money to send
    receiver = 2                                 # CHANGED: Sara is rank 2
    comm.send(amount, dest=receiver)             # send the amount to rank 2
    print("Ali sent Rs", amount, "to process", receiver)

# --- Rank 1 (Ahmed): sends a text message to rank 3 ---
if rank == 1:
    message = "Happy Birthday!"                  # CHANGED: the text to send
    receiver = 3                                 # CHANGED: Fatima is rank 3
    comm.send(message, dest=receiver)            # send the text to rank 3
    print("Ahmed sent '" + message + "' to process", receiver)

# --- Rank 2 (Sara): receives the money from rank 0 ---
if rank == 2:
    money = comm.recv(source=0)                  # wait for data from rank 0
    print("Sara received Rs", money, "from process 0")

# --- Rank 3 (Fatima): receives the message from rank 1 ---
if rank == 3:
    text = comm.recv(source=1)                   # wait for data from rank 1
    print("Fatima received the message:", text)