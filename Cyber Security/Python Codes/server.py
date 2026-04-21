# -*- coding: utf-8 -*-
"""
Created on Mon Dec 22 09:45:46 2025

@author: Nilaxi
"""

import socket

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to localhost and port
server_socket.bind(('localhost', 8080))

# Listen for incoming connections
server_socket.listen(1)
print("Server is listening...")

# Accept connection (3-way handshake completes here)
conn, addr = server_socket.accept()
print(f"Connected to client at {addr}")

# Receive data
data = conn.recv(1024)
print("Client says:", data.decode())

# Send response
conn.send(b"Connection established successfully")

# Close connection
conn.close()
server_socket.close()
