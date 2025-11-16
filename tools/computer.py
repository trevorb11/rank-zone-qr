"""Computer use tool implementation."""

import base64
import io
import os
import subprocess
from typing import Dict, Any, Literal
from PIL import Image
import pyautogui


class ComputerTool:
    """
    Computer use tool for Claude.

    Implements the computer_20250124 tool specification with screenshot capture,
    mouse control, and keyboard input capabilities.
    """

    def __init__(self, display_width: int = 1024, display_height: int = 768, display_number: int = 1):
        """
        Initialize the computer tool.

        Args:
            display_width: Width of the display in pixels
            display_height: Height of the display in pixels
            display_number: X11 display number
        """
        self.display_width = display_width
        self.display_height = display_height
        self.display_number = display_number

        # Set PyAutoGUI settings
        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0.1

        # Set display environment
        os.environ['DISPLAY'] = f':{display_number}'

    def get_tool_definition(self) -> Dict[str, Any]:
        """Return the tool definition for the Claude API."""
        return {
            "type": "computer_20250124",
            "name": "computer",
            "display_width_px": self.display_width,
            "display_height_px": self.display_height,
            "display_number": self.display_number,
        }

    def execute(self, action: str, **params) -> Dict[str, Any]:
        """
        Execute a computer action.

        Args:
            action: The action to perform (screenshot, click, type, etc.)
            **params: Action-specific parameters

        Returns:
            Result dictionary with action outcome
        """
        try:
            if action == "screenshot":
                return self._screenshot()
            elif action == "left_click":
                return self._left_click(params.get("coordinate"))
            elif action == "right_click":
                return self._right_click(params.get("coordinate"))
            elif action == "middle_click":
                return self._middle_click(params.get("coordinate"))
            elif action == "double_click":
                return self._double_click(params.get("coordinate"))
            elif action == "triple_click":
                return self._triple_click(params.get("coordinate"))
            elif action == "mouse_move":
                return self._mouse_move(params.get("coordinate"))
            elif action == "left_click_drag":
                return self._left_click_drag(params.get("start_coordinate"), params.get("end_coordinate"))
            elif action == "type":
                return self._type(params.get("text"))
            elif action == "key":
                return self._key(params.get("text"))
            elif action == "scroll":
                return self._scroll(
                    params.get("coordinate"),
                    params.get("scroll_direction"),
                    params.get("scroll_amount", 3)
                )
            elif action == "wait":
                return self._wait(params.get("duration", 1))
            else:
                return {"error": f"Unknown action: {action}"}
        except Exception as e:
            return {"error": f"Failed to execute {action}: {str(e)}"}

    def _screenshot(self) -> Dict[str, Any]:
        """Capture a screenshot of the display."""
        try:
            # Use scrot to capture screenshot
            screenshot_path = "/tmp/screenshot.png"
            subprocess.run(
                ["scrot", "-o", screenshot_path],
                check=True,
                env={"DISPLAY": f":{self.display_number}"}
            )

            # Read and encode the screenshot
            with open(screenshot_path, "rb") as f:
                screenshot_data = f.read()

            # Convert to base64
            base64_image = base64.b64encode(screenshot_data).decode("utf-8")

            # Clean up
            os.remove(screenshot_path)

            return {
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": "image/png",
                    "data": base64_image
                }
            }
        except Exception as e:
            return {"error": f"Failed to capture screenshot: {str(e)}"}

    def _validate_coordinate(self, coordinate: tuple) -> bool:
        """Validate that a coordinate is within display bounds."""
        if not coordinate or len(coordinate) != 2:
            return False
        x, y = coordinate
        return 0 <= x < self.display_width and 0 <= y < self.display_height

    def _left_click(self, coordinate: tuple) -> Dict[str, str]:
        """Perform a left click at the specified coordinate."""
        if not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        x, y = coordinate
        pyautogui.click(x, y, button='left')
        return {"status": "success", "action": "left_click", "coordinate": f"({x}, {y})"}

    def _right_click(self, coordinate: tuple) -> Dict[str, str]:
        """Perform a right click at the specified coordinate."""
        if not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        x, y = coordinate
        pyautogui.click(x, y, button='right')
        return {"status": "success", "action": "right_click", "coordinate": f"({x}, {y})"}

    def _middle_click(self, coordinate: tuple) -> Dict[str, str]:
        """Perform a middle click at the specified coordinate."""
        if not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        x, y = coordinate
        pyautogui.click(x, y, button='middle')
        return {"status": "success", "action": "middle_click", "coordinate": f"({x}, {y})"}

    def _double_click(self, coordinate: tuple) -> Dict[str, str]:
        """Perform a double click at the specified coordinate."""
        if not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        x, y = coordinate
        pyautogui.doubleClick(x, y)
        return {"status": "success", "action": "double_click", "coordinate": f"({x}, {y})"}

    def _triple_click(self, coordinate: tuple) -> Dict[str, str]:
        """Perform a triple click at the specified coordinate."""
        if not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        x, y = coordinate
        pyautogui.tripleClick(x, y)
        return {"status": "success", "action": "triple_click", "coordinate": f"({x}, {y})"}

    def _mouse_move(self, coordinate: tuple) -> Dict[str, str]:
        """Move mouse to the specified coordinate."""
        if not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        x, y = coordinate
        pyautogui.moveTo(x, y)
        return {"status": "success", "action": "mouse_move", "coordinate": f"({x}, {y})"}

    def _left_click_drag(self, start_coordinate: tuple, end_coordinate: tuple) -> Dict[str, str]:
        """Drag from start coordinate to end coordinate."""
        if not self._validate_coordinate(start_coordinate):
            return {"error": f"Invalid start coordinate: {start_coordinate}"}
        if not self._validate_coordinate(end_coordinate):
            return {"error": f"Invalid end coordinate: {end_coordinate}"}

        start_x, start_y = start_coordinate
        end_x, end_y = end_coordinate

        pyautogui.moveTo(start_x, start_y)
        pyautogui.dragTo(end_x, end_y, button='left')
        return {
            "status": "success",
            "action": "left_click_drag",
            "from": f"({start_x}, {start_y})",
            "to": f"({end_x}, {end_y})"
        }

    def _type(self, text: str) -> Dict[str, str]:
        """Type the specified text."""
        if not text:
            return {"error": "No text provided"}

        pyautogui.write(text, interval=0.05)
        return {"status": "success", "action": "type", "text": text[:50] + "..." if len(text) > 50 else text}

    def _key(self, text: str) -> Dict[str, str]:
        """Press a key or key combination."""
        if not text:
            return {"error": "No key provided"}

        # Handle key combinations (e.g., 'ctrl+s')
        if '+' in text:
            keys = text.split('+')
            pyautogui.hotkey(*keys)
        else:
            pyautogui.press(text)

        return {"status": "success", "action": "key", "key": text}

    def _scroll(self, coordinate: tuple, direction: str, amount: int) -> Dict[str, str]:
        """Scroll in the specified direction."""
        if coordinate and not self._validate_coordinate(coordinate):
            return {"error": f"Invalid coordinate: {coordinate}"}

        # Move to coordinate if provided
        if coordinate:
            x, y = coordinate
            pyautogui.moveTo(x, y)

        # Determine scroll amount based on direction
        scroll_clicks = amount * 120  # Standard scroll unit

        if direction == "down":
            pyautogui.scroll(-scroll_clicks)
        elif direction == "up":
            pyautogui.scroll(scroll_clicks)
        elif direction == "left":
            pyautogui.hscroll(-scroll_clicks)
        elif direction == "right":
            pyautogui.hscroll(scroll_clicks)
        else:
            return {"error": f"Invalid scroll direction: {direction}"}

        return {
            "status": "success",
            "action": "scroll",
            "direction": direction,
            "amount": str(amount)
        }

    def _wait(self, duration: float) -> Dict[str, str]:
        """Wait for the specified duration in seconds."""
        import time
        time.sleep(duration)
        return {"status": "success", "action": "wait", "duration": str(duration)}
