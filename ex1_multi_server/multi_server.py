
import socket
from multiprocessing import Process

def web_server(port, response_message):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", port))
    server.listen(5)
    print(f"Server running on port {port}")

    while True:
        client, address = server.accept()
        print(f"Connection from {address} on port {port}")
        client.send(response_message.encode("utf-8"))
        client.close()

if __name__ == "__main__":
    processes = []
    server_responses = {
        8000: "Hello from Server 1 on port 8000!",
        8001: "Welcome to Server 2 on port 8001!",
        8002: "Greetings from Server 3 on port 8002!",
    }

    for port, response in server_responses.items():
        p = Process(target=web_server, args=(port, response))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()