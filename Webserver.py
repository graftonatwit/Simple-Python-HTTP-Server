# Import socket module
#!/usr/bin/env python3
from socket import *
import sys  # In order to terminate the program

serverSocket = socket(AF_INET, SOCK_STREAM) # Create a TCP server socket
# Prepare a server socket
# Fill in start
serverPort = 6789   # Create a server socket
serverSocket.bind(("", serverPort))   # Bind the socket to a port
serverSocket.listen(1)                # Listen to at most 1 connections
# Fill in end
while True:
    # Establish the connection
    print("Ready to serve...")
    # Fill in start
    connectionSocket, addr = serverSocket.accept() # Fill in end
    # Fill in end
    try:
        # Fill in start
        sendMessage = connectionSocket.recv(1024).decode() # receive HTTP request
        file = sendMessage.split()[1][1:]  # Extract the filename from the HTTP request
        h = open(file, "r")  # Open the requested file
        output = h.read()  # Read the contents of the requested file
        h.close()
        # Fill in end
        # Send one HTTP header line into socket
        # Fill in start
        connectionSocket.send("HTTP/1.1 200 OK\n\r\n".encode()) # Send HTTP response
        # Fill in end
        # Send the content of the requested file to the client
        for i in range(0, len(output)): # Send the content of the requested file to the client
            connectionSocket.send(output[i].encode()) # Send the content of the requested file to the client
        connectionSocket.send("\n".encode()) # Send a blank line
        connectionSocket.close()
    except IOError:
        # Send response message for file not found
        # Fill in start
        connectionSocket.send("HTTP/1.1 404 Not Found\n\r\n".encode()) # Send HTTP response
        connectionSocket.send("<html><body><h1>404 Not Found </h1></body></html>\n".encode()) # Send HTTP response
        # Fill in end
        # Close client socket
        # Fill in start
        connectionSocket.close()
        # Fill in end
serverSocket.close()  # Close server socket
sys.exit()  # Terminate the program after sending the corresponding data