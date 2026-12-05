# =========================================================
# Course: Parallel and Distributed Computing
# File: pyro_client.py (Chapter 06 - Pyro4, First Example)
#
# Original: the client asked for a name and called the remote
#           method welcomeMessage().
#
# Modified: Hotel reception example.
#   - The CLIENT is a guest at the hotel front desk.
#   - The guest gives a name and a number of nights, then
#     calls two remote methods on the reception object.
#
# Main idea: the client finds the remote object by its NAME
# in the name server, then calls its methods like normal
# Python methods.
# =========================================================
import Pyro4                   # library for remote Python objects

name = input("What is your name? ").strip()                  # guest's name
nights = int(input("How many nights will you stay? "))       # CHANGED: new input

# PYRONAME:<name> asks the name server for the object's address.
# CHANGED: the name must match the one used in pyro_server.py
reception = Pyro4.Proxy("PYRONAME:hotel.reception")

print(reception.welcomeMessage(name))     # remote call 1: welcome message
print(reception.calculateBill(nights))    # CHANGED: remote call 2: the bill