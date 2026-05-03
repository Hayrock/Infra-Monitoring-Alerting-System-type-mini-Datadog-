import socket


def check_port() -> None:
    for port in range(1024):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.1)
            result = sock.connect_ex(("127.0.0.1", port))
            if result == 0:
                print(f"PORT: {port} is open")
