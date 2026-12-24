
import socket

def test_server(port):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", port))
    response = client.recv(1024).decode("utf-8")
    print(f"Response from port {port}: {response}")
    client.close()

if __name__ == "__main__":
    for port in [8000, 8001, 8002]:
        test_server(port)