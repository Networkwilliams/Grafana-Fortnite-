#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse

class FortniteStatsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Parse the URL
        parsed_path = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed_path.query)

        player_name = query.get('name', ['Unknown'])[0]

        # Mock Fortnite stats data
        mock_data = {
            "status": 200,
            "data": {
                "account": {
                    "name": player_name
                },
                "stats": {
                    "all": {
                        "overall": {
                            "wins": 342,
                            "kills": 8567,
                            "kd": 3.45,
                            "matches": 2890,
                            "winRate": 11.83,
                            "top10": 892,
                            "top25": 1456
                        },
                        "solo": {
                            "wins": 125,
                            "kills": 3102,
                            "kd": 3.21,
                            "matches": 1045
                        },
                        "duo": {
                            "wins": 98,
                            "kills": 2567,
                            "kd": 3.55,
                            "matches": 876
                        },
                        "squad": {
                            "wins": 119,
                            "kills": 2898,
                            "kd": 3.62,
                            "matches": 969
                        }
                    }
                }
            }
        }

        # Send response
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(mock_data).encode())

    def log_message(self, format, *args):
        # Suppress log messages
        pass

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8899), FortniteStatsHandler)
    print("Mock Fortnite API running on port 8899")
    server.serve_forever()
