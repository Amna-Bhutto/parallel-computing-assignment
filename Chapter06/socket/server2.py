# =========================================================
# Course: Parallel and Distributed Computing
# File: server2.py (Chapter 06 - Sockets, file transfer)
#
# Original: the server waited for a client, then sent the
#           file mytext.txt to it (port 60000).
#
# Modified: University result office example.
#   - The SERVER is the result office. It holds a result
#     card in the file mytext.txt.
#   - A CLIENT (student) asks for the result card, and the
#     server sends the file in small pieces.
#
# Main idea: a server can send a whole file over a socket by
# reading it in chunks. Run the server FIRST, then client2.py.
# =========================================================
import socket                  # built-in network library
import os                      # CHANGED: used to find the file path

HOST = 'localhost'             # CHANGED: this computer
PORT = 60000                   # the port the server listens on

# CHANGED: the file is always looked up next to this script
BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_FOLDER, 'mytext.txt')

# Create a TCP socket and start listening
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))      # attach the socket to the host and port
server.listen(15)              # allow up to 15 waiting clients
print('Result office is open. Waiting for students...')

while True:                    # keep serving students forever
    conn, address = server.accept()          # wait until a student connects
    print('Student connected from', address)

    request = conn.recv(1024)                # receive the student's request
    print('Request received:', request.decode())

    # CHANGED: the file is now closed correctly after sending
    with open(FILE_NAME, 'rb') as result_file:
        chunk = result_file.read(1024)       # read the first 1024 bytes
        while chunk:                         # repeat until the file ends
            conn.send(chunk)                 # send this piece to the student
            print('Sent', len(chunk), 'bytes')
            chunk = result_file.read(1024)   # read the next piece

    print('Result card sent')
    conn.send('\n->Thank you for visiting the result office'.encode())
    conn.close()                             # close this student's connection