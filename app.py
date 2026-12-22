import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 5000))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def translate_path(self, path):
        # Selalu tampilkan index.html untuk halaman utama
        if path in ("/", ""):
            path = "/index.html"
        return super().translate_path(path)


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), Handler)
    print(f"Server berjalan di http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Server dihentikan.")
        server.server_close()
