#!/usr/bin/env python3
"""
Res Q Bite — Local Development & Presentation Server
Serves the web application on http://localhost:8000 with CORS and clean MIME headers.
"""

import http.server
import socketserver
import os
import sys
import webbrowser

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Enable CORS and caching headers for smooth demo
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

def run_server():
    os.chdir(DIRECTORY)
    # Allow port reuse
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print("=" * 65)
            print("🌱  RES Q BITE — FOOD RESCUE & REDISTRIBUTION PLATFORM")
            print("    Tagline: Rescue Food. Reduce Waste. Share Goodness.")
            print("=" * 65)
            print(f"🚀  Server running at: http://localhost:{PORT}")
            print(f"📁  Serving directory: {DIRECTORY}")
            print("=" * 65)
            print("💡  Press Ctrl+C to stop the server.\n")
            
            # Optional auto-open
            if "--open" in sys.argv:
                webbrowser.open(f"http://localhost:{PORT}")
                
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑  Server stopped cleanly.")
    except Exception as e:
        print(f"\n❌  Error starting server on port {PORT}: {e}")

if __name__ == "__main__":
    run_server()
