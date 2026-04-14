import socket
import threading
import os

HOST = '0.0.0.0'
PORT = int(os.environ.get("PORT", 65432))  # مهم لـ Railway

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Server running on port {PORT}...")

clients = []

def handle_client(client):
    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg:
                break

            print(f"Client: {msg}")

            # broadcast لكل الكلاينتس
            for c in clients:
                if c != client:
                    c.send(msg.encode())

        except:
            break

    client.close()
    clients.remove(client)

while True:
    client, addr = server.accept()
    print(f"Connected from {addr}")
    clients.append(client)

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()