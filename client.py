# client.py
import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 12345))  # Connect to server
    print(client_socket.recv(1024).decode())  # Print welcome message

    while True:
        message = input("Enter message (or 'quit' to exit): ")
        if message.lower() == 'quit':
            break
        client_socket.sendall(message.encode())
        response = client_socket.recv(1024)
        print("Server response:", response.decode())

    client_socket.close()

if __name__ == "__main__":
    start_client()
