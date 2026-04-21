# -*- coding: utf-8 -*-
"""
Created on Mon Dec 22 09:46:06 2025

@author: Nilaxi
"""

import socket

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server (triggers 3-way handshake)
client_socket.connect(('localhost', 8080))
print("Connected to server")

# Send message
client_socket.send(b"Hello Server")

# Receive response
response = client_socket.recv(1024)
print("Server says:", response.decode())

# Close connection
client_socket.close()
