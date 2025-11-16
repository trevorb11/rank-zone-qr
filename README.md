# Claude Computer Use Tool Setup

This repository provides a complete implementation of Anthropic's Computer Use tool, allowing Claude to interact with desktop environments through screenshot capabilities, mouse/keyboard control, and autonomous desktop interaction.

## Overview

Claude can interact with computer environments through the computer use tool, which provides:

- **Screenshot capture**: See what's currently displayed on screen
- **Mouse control**: Click, drag, and move the cursor
- **Keyboard input**: Type text and use keyboard shortcuts
- **Desktop automation**: Interact with any application or interface
- **Bash execution**: Run shell commands
- **Text editing**: Create and modify files

## Features

This implementation includes:

- ✅ Docker-based isolated environment
- ✅ Computer use tool (`computer_20250124`)
- ✅ Bash tool (`bash_20250124`)
- ✅ Text editor tool (`text_editor_20250124`)
- ✅ Agent loop for autonomous task execution
- ✅ Streamlit web interface
- ✅ VNC support for remote viewing

## Prerequisites

- Docker installed and running
- Anthropic API key
- At least 4GB of free disk space

## Quick Start

### 1. Set your API key

```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

### 2. Build the Docker image

```bash
docker build -t claude-computer-use .
```

### 3. Run the container

```bash
docker run \
  -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
  -p 5900:5900 \
  -p 8501:8501 \
  -it claude-computer-use
```

### 4. Access the interface

Open your browser and navigate to:
- **Web Interface**: http://localhost:8501
- **VNC Viewer**: Connect to `localhost:5900`

## Usage

### Using the Web Interface

1. Open http://localhost:8501 in your browser
2. Enter your prompt in the chat interface
3. Claude will autonomously interact with the desktop to complete the task
4. View the conversation history and Claude's thinking process

### Example Prompts

Try these example prompts:

- "Take a screenshot of the desktop"
- "Open Firefox and navigate to anthropic.com"
- "Create a text file called hello.txt with 'Hello World' on the desktop"
- "Search for Python tutorials and save the first result"
- "List all files in the home directory"

### Using the Command Line

You can also run the agent loop directly from the command line:

```bash
docker exec -it <container_id> python3 /home/computeruse/app/agent_loop.py "Take a screenshot"
```

## Architecture

### Components

1. **Docker Container**: Isolated Ubuntu environment with X11 virtual display
2. **Tools Package**:
   - `ComputerTool`: Screenshot, mouse, and keyboard control
   - `BashTool`: Shell command execution
   - `TextEditorTool`: File creation and editing
3. **Agent Loop**: Orchestrates Claude API calls and tool execution
4. **Web UI**: Streamlit-based interface for user interaction

### Tool Implementations

#### Computer Tool (`computer_20250124`)

Supports these actions:
- `screenshot`: Capture the current display
- `left_click`, `right_click`, `middle_click`: Mouse clicks
- `double_click`, `triple_click`: Multiple clicks
- `mouse_move`: Move cursor to coordinates
- `left_click_drag`: Click and drag between coordinates
- `type`: Type text string
- `key`: Press key or key combination
- `scroll`: Scroll in any direction
- `wait`: Pause between actions

#### Bash Tool (`bash_20250124`)

Execute shell commands with:
- Command timeout (60 seconds)
- Output capture (stdout and stderr)
- Exit code reporting

#### Text Editor Tool (`text_editor_20250124`)

File operations:
- `view`: Read file contents
- `create`: Create new files
- `str_replace`: Replace strings in files
- `insert`: Insert text at specific lines

## Configuration

### Environment Variables

- `ANTHROPIC_API_KEY`: Your Anthropic API key (required)
- `WIDTH`: Display width in pixels (default: 1024)
- `HEIGHT`: Display height in pixels (default: 768)

### Display Settings

Keep display resolution at or below 1280x800 (WXGA) for best performance. Higher resolutions may cause accuracy issues.

## Security Considerations

⚠️ **Important Security Notice**

Computer use is a beta feature with unique risks:

1. **Use isolated environments**: Run in Docker containers or VMs with minimal privileges
2. **Limit sensitive data access**: Don't provide access to account credentials or sensitive files
3. **Restrict internet access**: Consider allowlisting domains
4. **Human oversight**: Confirm decisions with meaningful real-world consequences
5. **Prompt injection risks**: Be aware that Claude may follow instructions found in screenshots

This implementation includes:
- Containerized environment for isolation
- Non-root user execution
- Network isolation by default
- Read-only access to host filesystem (optional)

## Model Compatibility

This implementation uses the latest tool versions compatible with:

- Claude Sonnet 4 (`claude-sonnet-4-5`)
- Claude Opus 4 (`claude-opus-4`)
- Claude Sonnet 3.7 (deprecated)

Required beta header: `computer-use-2025-01-24`

## Advanced Usage

### Custom System Prompts

You can provide custom system prompts to guide Claude's behavior:

```python
from agent_loop import ComputerUseAgent

agent = ComputerUseAgent()
result = agent.run(
    user_prompt="Your task",
    system_prompt="You are an expert at web automation..."
)
```

### Adjusting Iteration Limits

Control the maximum number of agent loop iterations:

```python
agent = ComputerUseAgent(max_iterations=30)
```

### Enabling Extended Thinking

For complex tasks, enable Claude's thinking capability:

```python
result = agent.run(
    user_prompt="Complex task",
    enable_thinking=True,
    thinking_budget=2048
)
```

## Troubleshooting

### Display Issues

If the virtual display isn't working:
```bash
# Check if Xvfb is running
ps aux | grep Xvfb

# Restart Xvfb
killall Xvfb
Xvfb :1 -screen 0 1024x768x24 &
```

### API Errors

If you get API authentication errors:
```bash
# Verify your API key is set
echo $ANTHROPIC_API_KEY

# Check API key validity
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01"
```

### Tool Execution Failures

If tools fail to execute:
```bash
# Check Python dependencies
pip3 list | grep -E "anthropic|pyautogui|streamlit"

# Test screenshot capture
scrot /tmp/test.png
```

## Pricing

Computer use follows standard [tool use pricing](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview#pricing):

- System prompt overhead: 466-499 tokens
- Computer use tool: 735 tokens per tool definition
- Screenshot images: Charged based on image size
- Tool execution results: Charged based on returned content

## Development

### Project Structure

```
.
├── Dockerfile              # Container definition
├── start.sh               # Container startup script
├── requirements.txt       # Python dependencies
├── agent_loop.py         # Agent loop implementation
├── web_ui.py             # Streamlit web interface
└── tools/                # Tool implementations
    ├── __init__.py
    ├── computer.py       # Computer use tool
    ├── bash_tool.py      # Bash execution tool
    └── text_editor.py    # Text editor tool
```

### Running Tests

```bash
# Test computer tool
python3 -c "from tools import ComputerTool; t = ComputerTool(); print(t.execute('screenshot'))"

# Test bash tool
python3 -c "from tools import BashTool; t = BashTool(); print(t.execute('echo Hello'))"

# Test text editor tool
python3 -c "from tools import TextEditorTool; t = TextEditorTool(); print(t.execute('create', '/tmp/test.txt', file_text='Hello'))"
```

## Resources

- [Computer Use Documentation](https://docs.anthropic.com/en/docs/agents-and-tools/computer-use)
- [Anthropic Quickstarts Repository](https://github.com/anthropics/anthropic-quickstarts)
- [Tool Use Overview](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use)
- [API Reference](https://docs.anthropic.com/en/api/)

## License

This project is based on the Anthropic Computer Use reference implementation.

## Contributing

Contributions are welcome! Please ensure:

1. Code follows PEP 8 style guidelines
2. All tests pass
3. Documentation is updated
4. Security best practices are followed

## Support

For issues or questions:

1. Check the [troubleshooting section](#troubleshooting)
2. Review [Anthropic's documentation](https://docs.anthropic.com)
3. Open an issue in this repository

## Feedback

Please use [this form](https://forms.gle/BT1hpBrqDPDUrCqo7) to provide feedback on:
- Model response quality
- API usability
- Documentation quality
