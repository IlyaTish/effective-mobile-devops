import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

sys.argv[0] = "effective-backend"

HOST = "0.0.0.0"
PORT = 8080

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Hello from Effective Mobile!")
        else:
            self.send_error(404, "Not Found")

    def do_HEAD(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {self.client_address[0]} - {format % args}")

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), Handler)
    print(f"Backend listening on {HOST}:{PORT}")
    server.serve_forever()