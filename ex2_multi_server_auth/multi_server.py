
import socket
from multiprocessing import Process
import json
import datetime

# Server 8000: Authentication Server
def auth_server(port, log_port, data_server_port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", port))
    server.listen(5)
    print(f"Auth Server running on port {port}")

    while True:
        client, address = server.accept()
        print(f"Connection from {address}")

        # รับข้อมูล HTTP Request
        request = client.recv(1024).decode("utf-8")
        if not request:
            client.close()
            continue

        headers = request.split("\r\n")
        if "POST" in headers[0]:
            body = headers[-1]
            try:
                data = json.loads(body)
                username = data.get("username")
                password = data.get("password")

                if username == "admin" and password == "123":
                    # ขอข้อมูล JSON จาก Server 8001
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as data_client:
                        data_client.connect(("127.0.0.1", data_server_port))
                        data_client.send(b"GET / HTTP/1.1\r\n\r\n")
                        json_data = data_client.recv(4096).decode("utf-8")

                    response = f"HTTP/1.1 200 OK\r\n\r\nAuthentication Successful!\n{json_data}"

                    # บันทึก Log ใน Server 8002
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as log_client:
                        log_client.connect(("127.0.0.1", log_port))
                        log_client.send(f"{datetime.datetime.now()} - Login Success from {address}".encode("utf-8"))
                else:
                    response = "HTTP/1.1 401 Unauthorized\r\n\r\nInvalid Username or Password"

                    # บันทึก Log ใน Server 8002
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as log_client:
                        log_client.connect(("127.0.0.1", log_port))
                        log_client.send(f"{datetime.datetime.now()} - Login Failed from {address}".encode("utf-8"))
            except Exception as e:
                response = f"HTTP/1.1 400 Bad Request\r\n\r\nInvalid Data: {e}"
        else:
            response = "HTTP/1.1 405 Method Not Allowed\r\n\r\nPlease use POST request"

        client.send(response.encode("utf-8"))
        client.close()

# Server 8001: JSON Data Server
def data_server(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", port))
    server.listen(5)
    print(f"Data Server running on port {port}")

    json_data = {
        "message": "Welcome to the JSON Data Server",
        "status": "success",
        "data": {"info": "This is a sample JSON from Server 8001"}
    }

    while True:
        client, address = server.accept()
        print(f"Connection from {address}")
        client.send(json.dumps(json_data).encode("utf-8"))
        client.close()

# Server 8002: Logging Server
def log_server(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", port))
    server.listen(5)
    print(f"Log Server running on port {port}")

    with open("server_log.txt", "a") as log_file:
        while True:
            client, address = server.accept()
            print(f"Connection from {address}")
            log_data = client.recv(1024).decode("utf-8")
            print(f"Logging: {log_data}")
            log_file.write(log_data + "\n")
            log_file.flush()
            client.close()

if __name__ == "__main__":
    processes = []
    p1 = Process(target=auth_server, args=(8000, 8002, 8001))
    processes.append(p1)
    p1.start()

    p2 = Process(target=data_server, args=(8001,))
    processes.append(p2)
    p2.start()

    p3 = Process(target=log_server, args=(8002,))
    processes.append(p3)
    p3.start()

    for p in processes:
        p.join()