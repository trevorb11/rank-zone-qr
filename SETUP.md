# Claude Computer Use - Detailed Setup Guide

This guide provides step-by-step instructions for setting up and running the Claude Computer Use tool.

## Prerequisites

Before you begin, ensure you have:

1. **Docker** installed and running
   - [Install Docker Desktop](https://www.docker.com/products/docker-desktop/) for Mac/Windows
   - For Linux: `curl -fsSL https://get.docker.com -o get-docker.sh && sh get-docker.sh`

2. **Anthropic API Key**
   - Sign up at [console.anthropic.com](https://console.anthropic.com)
   - Generate an API key from your account settings

3. **System Requirements**
   - At least 4GB of free RAM
   - 4GB of free disk space
   - Internet connection for pulling Docker images and API calls

## Installation

### Option 1: Using Docker Compose (Recommended)

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd claude-computer-use
   ```

2. **Create environment file**
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env` and add your API key**
   ```bash
   nano .env  # or use your preferred editor
   ```

   Update:
   ```
   ANTHROPIC_API_KEY=sk-ant-...
   ```

4. **Start the container**
   ```bash
   docker-compose up -d
   ```

5. **Access the interface**
   - Web UI: http://localhost:8501
   - VNC: Connect to `localhost:5900` with a VNC viewer

### Option 2: Using Docker CLI

1. **Build the image**
   ```bash
   docker build -t claude-computer-use .
   ```

2. **Run the container**
   ```bash
   docker run -d \
     --name claude-computer-use \
     -e ANTHROPIC_API_KEY=your_api_key_here \
     -p 5900:5900 \
     -p 8501:8501 \
     claude-computer-use
   ```

3. **Access the interface**
   - Web UI: http://localhost:8501
   - VNC: Connect to `localhost:5900`

## Configuration

### Environment Variables

Edit the `.env` file or pass environment variables to customize:

```bash
# Required
ANTHROPIC_API_KEY=sk-ant-...

# Optional
WIDTH=1024              # Display width (800-1920)
HEIGHT=768             # Display height (600-1080)
MODEL=claude-sonnet-4-5  # Claude model to use
MAX_ITERATIONS=20      # Maximum agent loop iterations
THINKING_BUDGET=1024   # Tokens for thinking capability
```

### Display Resolution

For best performance, use these recommended resolutions:
- **1024x768** (default) - Best balance
- **1280x720** - Widescreen
- **1366x768** - Modern laptop
- **1280x800** - WXGA maximum recommended

Higher resolutions may impact performance and accuracy.

## Using the Web Interface

### First Steps

1. **Open http://localhost:8501**
2. **Configure settings in the sidebar**:
   - Enter your API key (if not set in environment)
   - Select your preferred model
   - Adjust display settings if needed

3. **Enter a prompt**:
   ```
   Take a screenshot of the desktop
   ```

4. **View Claude's response**:
   - See the conversation history
   - Expand thinking blocks to see reasoning
   - Check iteration count and status

### Example Workflows

#### Web Automation
```
Open Firefox, navigate to wikipedia.org, and search for "artificial intelligence"
```

#### File Management
```
Create a folder called "my_project" on the desktop and create a README.md file inside it
```

#### System Tasks
```
List all Python files in the home directory and count them
```

#### Complex Tasks
```
Research the top 3 Python web frameworks, create a comparison table, and save it as a text file
```

## Using VNC Viewer

To see the desktop environment in real-time:

1. **Install a VNC viewer**:
   - **Mac**: [RealVNC Viewer](https://www.realvnc.com/en/connect/download/viewer/)
   - **Windows**: [TightVNC](https://www.tightvnc.com/download.php)
   - **Linux**: `sudo apt install tigervnc-viewer`

2. **Connect to the server**:
   - Address: `localhost:5900`
   - No password required (by default)

3. **View Claude's actions**:
   - Watch Claude interact with the desktop
   - See mouse movements and clicks
   - Monitor application launches

## Command Line Usage

### Running Directly

Access the container and run the agent loop:

```bash
# Get container ID
docker ps

# Execute a command
docker exec -it <container_id> python3 /home/computeruse/app/agent_loop.py "Take a screenshot"
```

### Interactive Shell

Open a shell inside the container:

```bash
docker exec -it <container_id> /bin/bash
```

Then run commands directly:

```bash
cd /home/computeruse/app
python3 agent_loop.py "Your prompt here"
```

## Advanced Configuration

### Custom System Prompts

Create a file `custom_system_prompt.txt`:

```
You are an expert web automation assistant.
Always verify actions by taking screenshots.
Be thorough and methodical in your approach.
```

Then modify `web_ui.py` or `agent_loop.py` to load this file.

### Adjusting Tool Behavior

Edit the tool implementations in `tools/`:

- `computer.py`: Mouse/keyboard/screenshot behavior
- `bash_tool.py`: Command timeout, working directory
- `text_editor.py`: File operation defaults

### Network Configuration

By default, the container has full network access. To restrict:

```yaml
# In docker-compose.yml
services:
  claude-computer-use:
    networks:
      - isolated
    # ... other settings

networks:
  isolated:
    driver: bridge
```

## Monitoring and Logs

### View Container Logs

```bash
# Docker Compose
docker-compose logs -f

# Docker CLI
docker logs -f claude-computer-use
```

### Monitor Resource Usage

```bash
docker stats claude-computer-use
```

### Debug Mode

Enable verbose logging:

```bash
docker-compose up  # without -d flag for foreground mode
```

## Troubleshooting

### Container Won't Start

1. **Check logs**:
   ```bash
   docker logs claude-computer-use
   ```

2. **Verify API key**:
   ```bash
   docker exec claude-computer-use env | grep ANTHROPIC
   ```

3. **Restart container**:
   ```bash
   docker-compose restart
   ```

### Web Interface Not Accessible

1. **Check port binding**:
   ```bash
   docker port claude-computer-use
   ```

2. **Verify Streamlit is running**:
   ```bash
   docker exec claude-computer-use ps aux | grep streamlit
   ```

3. **Check firewall settings**:
   ```bash
   # Allow port 8501
   sudo ufw allow 8501
   ```

### VNC Connection Issues

1. **Verify VNC server**:
   ```bash
   docker exec claude-computer-use ps aux | grep x11vnc
   ```

2. **Test with telnet**:
   ```bash
   telnet localhost 5900
   ```

3. **Restart VNC server**:
   ```bash
   docker exec claude-computer-use pkill x11vnc
   docker exec claude-computer-use x11vnc -display :1 -forever -shared -rfbport 5900 -nopw &
   ```

### Tool Execution Errors

1. **Verify display**:
   ```bash
   docker exec claude-computer-use env | grep DISPLAY
   docker exec claude-computer-use xdpyinfo
   ```

2. **Test screenshot**:
   ```bash
   docker exec claude-computer-use scrot /tmp/test.png
   ```

3. **Check Python imports**:
   ```bash
   docker exec claude-computer-use python3 -c "from tools import ComputerTool; print('OK')"
   ```

## Performance Optimization

### Reduce Resolution

Lower resolution = faster processing:

```bash
# In .env
WIDTH=800
HEIGHT=600
```

### Limit Iterations

Prevent long-running tasks:

```bash
# In .env
MAX_ITERATIONS=10
```

### Disable Thinking

Save tokens and improve speed:

In web interface:
- Uncheck "Enable Thinking" in Advanced Settings

### Use Haiku Model

For simpler tasks, use a faster model:

```bash
# Note: Haiku doesn't support computer use yet
# Use Sonnet 3.5 for faster responses
MODEL=claude-sonnet-3-5-20241022
```

## Security Best Practices

1. **Never expose publicly**: This runs desktop automation - keep it on localhost
2. **Use strong API key security**: Don't commit `.env` to git
3. **Limit container capabilities**: Remove unnecessary permissions
4. **Monitor API usage**: Check console.anthropic.com for usage
5. **Sandbox sensitive operations**: Don't provide access to sensitive data
6. **Regular updates**: Keep Docker images and dependencies updated

## Maintenance

### Update Container

```bash
# Pull latest changes
git pull

# Rebuild
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Clean Up

```bash
# Remove containers
docker-compose down

# Remove volumes
docker-compose down -v

# Remove images
docker rmi claude-computer-use
```

### Backup Configuration

```bash
# Backup .env and volumes
cp .env .env.backup
docker run --rm -v claude-computer-use_anthropic-data:/data -v $(pwd):/backup ubuntu tar czf /backup/anthropic-data-backup.tar.gz /data
```

## Next Steps

- Read the [main README](README.md) for detailed documentation
- Review [Anthropic's Computer Use docs](https://docs.anthropic.com/en/docs/agents-and-tools/computer-use)
- Join the community and share feedback
- Build custom tools and workflows

## Getting Help

If you encounter issues:

1. Check this guide's troubleshooting section
2. Review container logs
3. Consult Anthropic's documentation
4. Open an issue in this repository
