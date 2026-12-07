
import json
from urllib.parse import urlsplit
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler


# Project folder
BASE_DIR = Path(__file__).resolve().parent


class WebhookReceiver(BaseHTTPRequestHandler):

    # Serve website files
    def do_GET(self):

        # Map browser URLs to project files
        files = {
            "/": "index.html",
            "/style.css": "style.css",
            "/script.js": "script.js"
        }

        # Extract URL path without query parameters
        path = urlsplit(self.path).path
        filename = files.get(path)

        if filename is None:
            self.send_error(404, "Page not found")
            return

        file_path = BASE_DIR / filename

        try:
            content = file_path.read_bytes()

            if filename.endswith(".html"):
                content_type = "text/html; charset=utf-8"

            elif filename.endswith(".css"):
                content_type = "text/css; charset=utf-8"

            else:
                content_type = "application/javascript; charset=utf-8"

            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()

            self.wfile.write(content)

        except FileNotFoundError:
            self.send_error(404, "Website file not found")

    # Receive webhook notifications
    def do_POST(self):

        # Check webhook endpoint
        if urlsplit(self.path).path != "/webhook":
            self.send_error(404, "Endpoint not found")
            return

        try:

            # Read incoming request data
            content_length = int(self.headers.get("Content-Length", 0))

            if content_length <= 0 or content_length > 10000:
                self.send_error(400, "Invalid request size")
                return

            received_data = self.rfile.read(content_length)

            # Convert JSON into Python dictionary
            payment = json.loads(received_data.decode("utf-8"))

            # Validate JSON object
            if not isinstance(payment, dict):
                self.send_error(400, "Invalid JSON data")
                return

            # Validate required information
            required_fields = [
                "student",
                "course",
                "amount",
                "event",
                "status"
            ]

            for field in required_fields:
                if field not in payment:
                    self.send_error(400, f"Missing field: {field}")
                    return

            # Validate student name
            if not isinstance(payment["student"], str) or not payment["student"].strip():
                self.send_error(400, "Invalid student name")
                return

            # Validate course name
            if not isinstance(payment["course"], str) or not payment["course"].strip():
                self.send_error(400, "Invalid course name")
                return

            # Validate amount
            if (
                isinstance(payment["amount"], bool)
                or not isinstance(payment["amount"], (int, float))
                or payment["amount"] <= 0
            ):
                self.send_error(400, "Invalid payment amount")
                return

            # Display received information in terminal
            print("\n========== WEBHOOK RECEIVED ==========")
            print("Student Name:", payment["student"])
            print("Course:", payment["course"])
            print("Amount:", payment["amount"])
            print("Event:", payment["event"])
            print("Status:", payment["status"])
            print("======================================")

            # Prepare response containing received data
            response_data = {
                "message": "Webhook received successfully!",
                "received_data": payment
            }

            # Convert response dictionary into JSON bytes
            response_json = json.dumps(response_data).encode("utf-8")

            # Send HTTP success response
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response_json)))
            self.end_headers()

            # Send response back to JavaScript
            self.wfile.write(response_json)

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_error(400, "Invalid JSON data")

        except (ValueError, TypeError):
            self.send_error(400, "Invalid request data")


# Create HTTP server
server = HTTPServer(
    ("127.0.0.1", 8004),
    WebhookReceiver
)

print("Student Payment Webhook Started...")
print("Website: http://127.0.0.1:8004/")
print("Webhook: http://127.0.0.1:8004/webhook")
print("Waiting for requests...")

server.serve_forever()
