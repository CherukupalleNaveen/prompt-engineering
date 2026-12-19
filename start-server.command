#!/bin/bash
# Double-click (macOS) or run: ./start-server.command
# Serves the course on your Wi-Fi so any device on the same network can open it.
cd "$(dirname "$0")"
PORT=8000
IP=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || hostname -I 2>/dev/null | awk '{print $1}')
echo "=============================================="
echo " Prompt Engineering course is running"
echo "  On this laptop:     http://localhost:$PORT"
echo "  Other devices/TV:   http://$IP:$PORT"
echo " (same Wi-Fi; if macOS asks, click 'Allow' for Python)"
echo " Press Ctrl+C or close this window to stop."
echo "=============================================="
python3 -m http.server $PORT --bind 0.0.0.0
