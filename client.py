
import socket
import os

HOST = "127.0.0.1"
PORT = 9999
BUFFER_SIZE = 2048


def send_file(filepath, destination=None):
    if not os.path.isfile(filepath):
        raise FileNotFoundError(filepath)

    if destination is None:
        destination = os.path.basename(filepath)

    # Build fixed-size filename header
    header = destination.encode("utf-8")

    if len(header) > 128:
        raise ValueError("Filename header exceeds 128 bytes")

    header = header.ljust(128, b"\0")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))

        # Send header
        client.sendall(header)

        # Send file
        with open(filepath, "rb") as file:
            while chunk := file.read(BUFFER_SIZE):
                client.sendall(chunk)

        # Signal end of file
        client.shutdown(socket.SHUT_WR)

    print(f"Successfully sent {filepath} as {destination}")


if __name__ == "__main__":
    send_file("example.txt", "received.txt")
