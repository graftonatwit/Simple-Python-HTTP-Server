# Simple-Python-HTTP-Server
The server listens for incoming TCP connections, processes HTTP requests, and serves requested files from the local directory.
Simple Python HTTP Server
Overview

This project implements a basic HTTP web server using Python’s built-in socket library.
The server listens for incoming TCP connections, processes HTTP requests, and serves requested files from the local directory.

It demonstrates fundamental concepts of:

Socket programming

HTTP request/response handling

Client-server communication

Features

Handles HTTP GET requests

Serves static files from the server directory

Returns:

200 OK for successful requests

404 Not Found if the file does not exist

Simple and lightweight implementation using raw sockets

How It Works

The server:

Creates a TCP socket

Binds to port 6789

Listens for incoming connections

When a client connects:

Receives the HTTP request

Extracts the requested filename

Opens and reads the file

Response:

If file exists → sends 200 OK + file content

If file not found → sends 404 Not Found + HTML error page

Usage
1️⃣ Run the server
python3 server.py

You should see:

Ready to serve...
2️⃣ Open in browser

Go to:

http://localhost:6789/filename.html

Example:

http://localhost:6789/index.html
Example
Request:
GET /index.html HTTP/1.1
Successful Response:
HTTP/1.1 200 OK

contents of index.html

Error Response:
HTTP/1.1 404 Not Found
<html><body><h1>404 Not Found</h1></body></html>
What is this?
File Structure
project-folder/
│── server.py
│── index.html
│── other_files.html

All files must be in the same directory as the server

Limitations

Handles only one client at a time (listen(1))

Supports only GET requests

Sends files character by character (inefficient for large files)

No MIME types (always treated as plain text)

No concurrency (no threading or async handling)

Possible Improvements

Add multi-threading to handle multiple clients

Support binary files (images, CSS, JS)

Send proper HTTP headers (Content-Type, Content-Length)

Improve performance by sending file in chunks

Add logging and error handling

Author

Trevor Grafton

Built as a foundational project to understand networking and HTTP protocols
