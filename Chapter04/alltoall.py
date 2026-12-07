# =========================================================
# Course: Parallel and Distributed Computing
# File: alltoall.py (Chapter 04 - MPI)
#
# Original: every process created a numpy array and Alltoall()
#           exchanged one element with every other process.
#
# Modified: Gift exchange example (4 processes).
#   - Every process is a FRIEND.
#   - Each friend prepares one gift for EVERY friend
#     (including himself/herself).
#   - alltoall() delivers gift number j to friend j, and each
#     friend receives one gift from everybody.
#   - CHANGED: plain Python lists and lowercase alltoall(),
#     so numpy is not needed.
#
# Main idea: all-to-all = EVERY process sends a DIFFERENT item
# to EVERY other process and receives one item from each.
# =========================================================
from mpi4py import MPI          # MPI tools for Python

comm = MPI.COMM_WORLD           # the group of all processes
size = comm.Get_size()          # total number of friends
rank = comm.Get_rank()          # this friend's number

# CHANGED: gifts to send. Item j in this list goes to friend j.
# Example: friend 2 prepares "gift 2->0", "gift 2->1", "gift 2->2", ...
gifts_to_send = ["gift " + str(rank) + "->" + str(j) for j in range(size)]

# alltoall() sends item j to process j and returns the list of
# items that all processes sent to THIS process.
gifts_received = comm.alltoall(gifts_to_send)

print("Friend", rank, "sent", gifts_to_send)
print("Friend", rank, "received", gifts_received)