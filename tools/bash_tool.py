"""Bash tool implementation for executing shell commands."""

import subprocess
import os
from typing import Dict, Any


class BashTool:
    """
    Bash tool for executing shell commands.

    Implements the bash_20250124 tool specification.
    """

    def __init__(self, working_directory: str = "/home/computeruse"):
        """
        Initialize the bash tool.

        Args:
            working_directory: Default working directory for commands
        """
        self.working_directory = working_directory

    def get_tool_definition(self) -> Dict[str, Any]:
        """Return the tool definition for the Claude API."""
        return {
            "type": "bash_20250124",
            "name": "bash"
        }

    def execute(self, command: str, restart: bool = False) -> Dict[str, Any]:
        """
        Execute a bash command.

        Args:
            command: The bash command to execute
            restart: Whether to restart the shell (not implemented in this version)

        Returns:
            Result dictionary with command output
        """
        try:
            # Execute the command
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                cwd=self.working_directory,
                timeout=60  # 60 second timeout
            )

            output = ""
            if result.stdout:
                output += result.stdout
            if result.stderr:
                output += result.stderr

            return {
                "output": output if output else "Command executed successfully (no output)",
                "exit_code": result.returncode
            }

        except subprocess.TimeoutExpired:
            return {
                "error": "Command timed out after 60 seconds",
                "exit_code": -1
            }
        except Exception as e:
            return {
                "error": f"Failed to execute command: {str(e)}",
                "exit_code": -1
            }
