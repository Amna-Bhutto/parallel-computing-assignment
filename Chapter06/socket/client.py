# =========================================================
# Course: Parallel and Distributed Computing
# File: client.py (Chapter 06 - Sockets)
#
# Original: the client connected to the server and printed
#           the time it received.
#
# Modified: Bank token machine example.
#   - The CLIENT is a customer who asks the token machine
#     for a token number and prints it.
#
# Main idea: the client must use the SAME host and port as
# the server.
# =========================================================
import socket                  # built-in network library

HOST = 'localhost'             # CHANGED: must match the server
PORT = 9999                    # must match the server

# Create a TCP socket
customer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
customer.connect((HOST, PORT))         # connect to the token machine

reply = customer.recv(1024)            # receive up to 1024 bytes
customer.close()                       # close the connection

print('Token machine says:', reply.decode('ascii'))   # CHANGED: new message