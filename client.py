"""
Multi-client TCP Chat Client (CLI)
Usage: python client.py
"""
import socket
import threading
import sys

HOST = "127.0.0.1"
PORT = 55555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == "NICK":
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except Exception:
            print("Connection closed by the server.")
            client.close()
            break

def write():
    while True:
        try:
            msg = input()
            if msg.strip() == "":
                continue
            client.send(f"{nickname}: {msg}".encode('utf-8'))
        except Exception:
            break

if __name__ == "__main__":
    try:
        client.connect((HOST, PORT))
    except Exception as e:
        print("Could not connect to server:", e)
        sys.exit(1)

    nickname = input("Choose your nickname: ").strip() or "Anonymous"

    recv_thread = threading.Thread(target=receive)
    recv_thread.daemon = True
    recv_thread.start()

    write()
