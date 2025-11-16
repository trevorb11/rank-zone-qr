# Anthropic Computer Use Demo
# Based on the reference implementation at https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo

FROM ubuntu:22.04

# Prevent interactive prompts during package installation
ENV DEBIAN_FRONTEND=noninteractive

# Set display environment variables
ENV DISPLAY=:1
ENV WIDTH=1024
ENV HEIGHT=768

# Install system dependencies
RUN apt-get update && apt-get install -y \
    # X11 and display
    xvfb \
    x11vnc \
    xdotool \
    scrot \
    imagemagick \
    # Window manager and UI
    mutter \
    tint2 \
    # Applications
    firefox \
    libreoffice \
    gedit \
    nautilus \
    # Development tools
    python3.11 \
    python3-pip \
    git \
    curl \
    wget \
    vim \
    # Utilities
    sudo \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd -m -s /bin/bash computeruse && \
    echo "computeruse ALL=(ALL) NOPASSWD:ALL" >> /etc/sudoers

# Switch to non-root user
USER computeruse
WORKDIR /home/computeruse

# Copy application files
COPY --chown=computeruse:computeruse . /home/computeruse/app

# Install Python dependencies
WORKDIR /home/computeruse/app
RUN pip3 install --user --no-cache-dir \
    anthropic \
    pillow \
    pynput \
    pyautogui \
    streamlit \
    python-xlib

# Create necessary directories
RUN mkdir -p /home/computeruse/.anthropic \
    /home/computeruse/.vnc \
    /home/computeruse/Desktop

# Expose ports
# 5900: VNC
# 8501: Streamlit
# 6080: noVNC web interface
# 8080: HTTP server
EXPOSE 5900 8501 6080 8080

# Copy startup script
COPY --chown=computeruse:computeruse start.sh /home/computeruse/start.sh
RUN chmod +x /home/computeruse/start.sh

# Set entrypoint
ENTRYPOINT ["/home/computeruse/start.sh"]
