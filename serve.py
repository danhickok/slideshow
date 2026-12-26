import http.server
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import mimetypes

class NoCacheHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
  def end_headers(self):
    self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
    self.send_header("Pragma", "no-cache")
    self.send_header("Expires", "0")
    super().end_headers()

PORT = 8000
Handler = NoCacheHTTPRequestHandler

mimetypes.init()
mimetypes.add_type('text/javascript', '.js')
mimetypes.add_type('text/javascript', '.mjs')

server = ThreadingHTTPServer(("localhost", PORT), Handler)
print(f"Serving at http://localhost:{PORT}")
server.serve_forever()
