import json
import mimetypes
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

from connect_memory_with_llm import answer_question


BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


class ChatbotRequestHandler(SimpleHTTPRequestHandler):
    server_version = "MedicalRAGChatbot/1.0"

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))

    def do_GET(self):
        parsed_path = urlparse(self.path).path

        if parsed_path in ("/", "/index.html"):
            self.serve_file(TEMPLATE_DIR / "index.html")
            return

        if parsed_path.startswith("/static/"):
            relative_path = unquote(parsed_path.removeprefix("/static/"))
            requested_file = (STATIC_DIR / relative_path).resolve()

            if STATIC_DIR.resolve() not in requested_file.parents:
                self.send_error(403, "Forbidden")
                return

            self.serve_file(requested_file)
            return

        if parsed_path == "/health":
            self.send_json({"status": "ok"})
            return

        self.send_error(404, "Not found")

    def do_POST(self):
        parsed_path = urlparse(self.path).path
        if parsed_path != "/api/chat":
            self.send_error(404, "Not found")
            return

        try:
            payload = self.read_json_body()
            message = payload.get("message", "")
            response = answer_question(message)
            self.send_json(response)
        except ValueError as exc:
            self.send_json({"error": str(exc)}, status=400)
        except Exception as exc:
            self.send_json(
                {
                    "error": (
                        "I am sorry, I could not generate a response right now. "
                        f"{exc}"
                    )
                },
                status=500,
            )

    def read_json_body(self):
        content_length = int(self.headers.get("Content-Length", "0"))
        if content_length <= 0:
            return {}

        raw_body = self.rfile.read(content_length)
        return json.loads(raw_body.decode("utf-8"))

    def serve_file(self, file_path):
        if not file_path.exists() or not file_path.is_file():
            self.send_error(404, "Not found")
            return

        content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        content = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def send_json(self, payload, status=200):
        content = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)


def run_server():
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer((host, port), ChatbotRequestHandler)
    print(f"Medical RAG chatbot UI running at http://{host}:{port}")
    print("Press Ctrl+C to stop.")
    server.serve_forever()


if __name__ == "__main__":
    run_server()
