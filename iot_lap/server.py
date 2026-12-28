from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json
from irrigation import pump_status

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/moisture":
            self.send_error(404)
            return
        try:
            moisture = int(parse_qs(url.query)["value"][0])
            if not 0 <= moisture <= 100:
                raise ValueError()
        except (KeyError, ValueError):
            self.send_error(400, "Enter a value from 0 to 100")
            return

        data = {"moisture": moisture, "pump": pump_status(moisture)}
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

print("Server running on http://127.0.0.1:8000")
HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()