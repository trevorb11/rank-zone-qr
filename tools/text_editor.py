"""Text editor tool implementation for file editing."""

import os
from typing import Dict, Any, Optional


class TextEditorTool:
    """
    Text editor tool for file manipulation.

    Implements the text_editor_20250124 tool specification with
    str_replace functionality for editing files.
    """

    def __init__(self, working_directory: str = "/home/computeruse"):
        """
        Initialize the text editor tool.

        Args:
            working_directory: Default working directory for file operations
        """
        self.working_directory = working_directory

    def get_tool_definition(self) -> Dict[str, Any]:
        """Return the tool definition for the Claude API."""
        return {
            "type": "text_editor_20250124",
            "name": "str_replace_editor"
        }

    def execute(
        self,
        command: str,
        path: str,
        file_text: Optional[str] = None,
        old_str: Optional[str] = None,
        new_str: Optional[str] = None,
        insert_line: Optional[int] = None,
        view_range: Optional[list] = None
    ) -> Dict[str, Any]:
        """
        Execute a text editor command.

        Args:
            command: Command to execute (view, create, str_replace, insert, undo_edit)
            path: File path relative to working directory
            file_text: Full file text for create command
            old_str: String to replace for str_replace command
            new_str: Replacement string for str_replace command
            insert_line: Line number for insert command
            view_range: [start, end] line range for view command

        Returns:
            Result dictionary with command outcome
        """
        # Resolve full path
        if not os.path.isabs(path):
            full_path = os.path.join(self.working_directory, path)
        else:
            full_path = path

        try:
            if command == "view":
                return self._view(full_path, view_range)
            elif command == "create":
                return self._create(full_path, file_text)
            elif command == "str_replace":
                return self._str_replace(full_path, old_str, new_str)
            elif command == "insert":
                return self._insert(full_path, insert_line, new_str)
            else:
                return {"error": f"Unknown command: {command}"}

        except Exception as e:
            return {"error": f"Failed to execute {command}: {str(e)}"}

    def _view(self, path: str, view_range: Optional[list] = None) -> Dict[str, Any]:
        """View file contents."""
        try:
            if not os.path.exists(path):
                return {"error": f"File not found: {path}"}

            with open(path, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            if view_range:
                start, end = view_range
                start = max(0, start - 1)  # Convert to 0-indexed
                end = min(len(lines), end)
                lines = lines[start:end]

            content = ''.join(lines)
            return {
                "content": content,
                "line_count": len(lines)
            }

        except Exception as e:
            return {"error": f"Failed to read file: {str(e)}"}

    def _create(self, path: str, file_text: str) -> Dict[str, Any]:
        """Create a new file with the given content."""
        try:
            # Create directory if it doesn't exist
            directory = os.path.dirname(path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)

            with open(path, 'w', encoding='utf-8') as f:
                f.write(file_text)

            return {
                "status": "success",
                "message": f"File created: {path}",
                "size": len(file_text)
            }

        except Exception as e:
            return {"error": f"Failed to create file: {str(e)}"}

    def _str_replace(self, path: str, old_str: str, new_str: str) -> Dict[str, Any]:
        """Replace a string in the file."""
        try:
            if not os.path.exists(path):
                return {"error": f"File not found: {path}"}

            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            if old_str not in content:
                return {"error": f"String not found in file: {old_str[:100]}"}

            # Count occurrences
            count = content.count(old_str)
            if count > 1:
                return {"error": f"String appears {count} times in file. Please be more specific."}

            # Replace the string
            new_content = content.replace(old_str, new_str, 1)

            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)

            return {
                "status": "success",
                "message": f"Replaced 1 occurrence in {path}",
                "old_length": len(old_str),
                "new_length": len(new_str)
            }

        except Exception as e:
            return {"error": f"Failed to replace string: {str(e)}"}

    def _insert(self, path: str, line: int, text: str) -> Dict[str, Any]:
        """Insert text at a specific line."""
        try:
            if not os.path.exists(path):
                return {"error": f"File not found: {path}"}

            with open(path, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            # Insert the text
            if line > len(lines):
                lines.append(text + '\n')
            else:
                lines.insert(line - 1, text + '\n')

            with open(path, 'w', encoding='utf-8') as f:
                f.writelines(lines)

            return {
                "status": "success",
                "message": f"Inserted text at line {line} in {path}",
                "new_line_count": len(lines)
            }

        except Exception as e:
            return {"error": f"Failed to insert text: {str(e)}"}
