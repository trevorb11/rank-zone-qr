#!/bin/bash
set -e

# Start Xvfb (X Virtual Frame Buffer)
echo "Starting Xvfb..."
Xvfb :1 -screen 0 ${WIDTH}x${HEIGHT}x24 &
XVFB_PID=$!
sleep 2

# Start window manager
echo "Starting Mutter window manager..."
DISPLAY=:1 mutter --replace &
sleep 2

# Start panel
echo "Starting Tint2 panel..."
DISPLAY=:1 tint2 &

# Start VNC server for remote viewing
echo "Starting VNC server..."
x11vnc -display :1 -forever -shared -rfbport 5900 -nopw &

# Start the Streamlit web interface
echo "Starting Streamlit web interface..."
cd /home/computeruse/app
streamlit run web_ui.py --server.port 8501 --server.address 0.0.0.0 &

echo "========================================="
echo "Computer Use Demo is ready!"
echo "========================================="
echo "Web Interface: http://localhost:8501"
echo "VNC: localhost:5900"
echo "Display: ${WIDTH}x${HEIGHT}"
echo "========================================="

# Keep container running
wait $XVFB_PID
