# =========================================================
# Course: Parallel and Distributed Computing
# File: server.py (Chapter 06 - Sockets)
#
# Original: the server sent the current time to every client
#           that connected.
#
# Modified: Bank token machine example.
#   - The SERVER is the token machine.
#   - Every CLIENT (customer) that connects receives the
#     next token number (1, 2, 3, ...).
#
# Main idea: a server waits for connections. A client
# connects to the same host and port and receives data.
# Run the server FIRST, then the client in another terminal.
# =========================================================
import socket                  # built-in network library

HOST = 'localhost'             # CHANGED: this computer (original: gethostname())
PORT = 9999                    # the port the server listens on

# Create a TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))      # attach the socket to the host and port
server.listen(5)               # allow up to 5 waiting clients
print('Token machine is ready. Waiting for customers...')

token = 0                      # CHANGED: counter for token numbers

while True:                    # keep serving customers forever
    client, address = server.accept()   # wait until a client connects
    token = token + 1                   # next token number
    print('Customer connected from', address, '-> token', token)

    message = 'Your token number is ' + str(token)
    client.send(message.encode('ascii'))   # send the token to the client
    client.close()                         # close this customer's connection