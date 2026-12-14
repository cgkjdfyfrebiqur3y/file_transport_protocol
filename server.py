
import socketserver
import os

HOST = "0.0.0.0"
PORT = 9999
BUFFER_SIZE = 2048
UPLOAD_DIR = "uploads"


class TransportHandler(socketserver.BaseRequestHandler):
    def handle(self):
        # Receive the complete 128-byte header
        header = b""

        while len(header) < 128:
            chunk = self.request.recv(128 - len(header))
            if not chunk:
                return
            header += chunk

        filename = header.decode("utf-8").rstrip("\0")

        # Prevent directory traversal
        filename = os.path.basename(filename)

        if not filename:
            return

        os.makedirs(UPLOAD_DIR, exist_ok=True)
        filepath = os.path.join(UPLOAD_DIR, filename)

        print(f"Receiving: {filename}")

        # Receive file contents
        with open(filepath, "wb") as wfile:
            while True:
                rq = self.request.recv(BUFFER_SIZE)

                if not rq:
                    break

                wfile.write(rq)

        print(f"Saved: {filepath}")


if __name__ == "__main__":
    with socketserver.ThreadingTCPServer((HOST, PORT), TransportHandler) as server:
        print(f"Listening on {HOST}:{PORT}")
        server.serve_forever()
