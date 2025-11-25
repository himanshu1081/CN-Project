"""
Multi-client TCP Chat Server
Usage: python server.py
"""
import socket
import threading

HOST = "0.0.0.0"
PORT = 55555

clients = []
nicknames = []

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Server listening on {HOST}:{PORT}")

def broadcast(message, _client=None):
    for client in clients:
        try:
            if client != _client:
                client.send(message)
        except Exception:
            # ignore broken pipes here; cleanup handled elsewhere
            pass

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            if not message:
                raise ConnectionResetError()
            broadcast(message, _client=client)
        except Exception:
            if client in clients:
                idx = clients.index(client)
                clients.remove(client)
                nickname = nicknames.pop(idx)
                client.close()
                leave_msg = f"[SERVER] {nickname} left the chat.".encode('utf-8')
                broadcast(leave_msg)
            break

def receive_connections():
    while True:
        client, address = server.accept()
        print(f"Connected with {address}")
        client.send("NICK".encode('utf-8'))
        try:
            nickname = client.recv(1024).decode('utf-8')
        except Exception:
            client.close()
            continue

        nicknames.append(nickname)
        clients.append(client)

        print(f"Nickname is {nickname}")
        broadcast(f"[SERVER] {nickname} joined the chat.".encode('utf-8'))
        client.send("Connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.daemon = True
        thread.start()

if __name__ == "__main__":
    receive_connections()
