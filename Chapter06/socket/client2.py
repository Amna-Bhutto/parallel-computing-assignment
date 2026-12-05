# =========================================================
# Course: Parallel and Distributed Computing
# File: client2.py (Chapter 06 - Sockets, file transfer)
#
# Original: the client connected to the server, sent a hello
#           message and saved the file it received.
#
# Modified: University result office example.
#   - The CLIENT is a student who asks the result office
#     for the result card.
#   - The file arrives in pieces and is saved as received.txt.
#
# Main idea: the client keeps reading until the server closes
# the connection. Then it knows the whole file has arrived.
# =========================================================
import socket                  # built-in network library
import os                      # CHANGED: used to find the file path

HOST = 'localhost'             # CHANGED: must match the server
PORT = 60000                   # must match the server

# CHANGED: save received.txt next to this script
BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
SAVE_AS = os.path.join(BASE_FOLDER, 'received.txt')

# Create a TCP socket and connect to the result office
student = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
student.connect((HOST, PORT))

# CHANGED: new request message
student.send('Please send my result card'.encode())

with open(SAVE_AS, 'wb') as received_file:      # open the file for writing
    print('File opened, waiting for data...')
    while True:                                 # keep receiving
        data = student.recv(1024)               # receive up to 1024 bytes
        if not data:                            # empty = server closed the connection
            break
        print('Data =>', data.decode())          # show what arrived
        received_file.write(data)                # save it into the file

student.close()                                  # close the connection
print('Result card received and saved as received.txt')   # CHANGED: new message