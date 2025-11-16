"""Agent loop for Claude Computer Use."""

import os
import anthropic
from typing import List, Dict, Any, Optional
from tools import ComputerTool, BashTool, TextEditorTool


class ComputerUseAgent:
    """
    Agent loop for Claude Computer Use.

    Manages the conversation between Claude and the computer use tools,
    handling the request-response cycle until the task is complete.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "claude-sonnet-4-5",
        display_width: int = 1024,
        display_height: int = 768,
        max_iterations: int = 20
    ):
        """
        Initialize the computer use agent.

        Args:
            api_key: Anthropic API key (defaults to ANTHROPIC_API_KEY env var)
            model: Claude model to use
            display_width: Display width in pixels
            display_height: Display height in pixels
            max_iterations: Maximum number of agent loop iterations
        """
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment")

        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.model = model
        self.max_iterations = max_iterations

        # Initialize tools
        self.computer_tool = ComputerTool(
            display_width=display_width,
            display_height=display_height
        )
        self.bash_tool = BashTool()
        self.text_editor_tool = TextEditorTool()

        # Tool registry
        self.tools = {
            "computer": self.computer_tool,
            "bash": self.bash_tool,
            "str_replace_editor": self.text_editor_tool
        }

    def get_tool_definitions(self) -> List[Dict[str, Any]]:
        """Get tool definitions for the Claude API."""
        return [
            self.computer_tool.get_tool_definition(),
            self.bash_tool.get_tool_definition(),
            self.text_editor_tool.get_tool_definition()
        ]

    def run(
        self,
        user_prompt: str,
        system_prompt: Optional[str] = None,
        enable_thinking: bool = True,
        thinking_budget: int = 1024
    ) -> Dict[str, Any]:
        """
        Run the agent loop with a user prompt.

        Args:
            user_prompt: The user's request
            system_prompt: Optional system prompt for Claude
            enable_thinking: Whether to enable Claude's thinking capability
            thinking_budget: Token budget for thinking (only for Claude 3.7+)

        Returns:
            Dictionary with final response and conversation history
        """
        # Initialize messages
        messages = [{"role": "user", "content": user_prompt}]

        # Build API parameters
        api_params = {
            "model": self.model,
            "max_tokens": 4096,
            "messages": messages,
            "tools": self.get_tool_definitions(),
            "betas": ["computer-use-2025-01-24"]
        }

        if system_prompt:
            api_params["system"] = system_prompt

        if enable_thinking:
            api_params["thinking"] = {
                "type": "enabled",
                "budget_tokens": thinking_budget
            }

        iteration = 0
        final_response = None

        print(f"Starting agent loop with prompt: {user_prompt[:100]}...")
        print("=" * 60)

        while iteration < self.max_iterations:
            iteration += 1
            print(f"\nIteration {iteration}/{self.max_iterations}")

            # Call Claude API
            try:
                response = self.client.beta.messages.create(**api_params)
            except Exception as e:
                return {
                    "error": f"API call failed: {str(e)}",
                    "messages": messages
                }

            # Add assistant response to messages
            assistant_content = []

            # Process response content blocks
            has_tool_use = False
            for block in response.content:
                if block.type == "thinking":
                    print(f"\n[Thinking]: {block.thinking[:200]}...")
                    assistant_content.append({
                        "type": "thinking",
                        "thinking": block.thinking
                    })
                elif block.type == "text":
                    print(f"\n[Claude]: {block.text}")
                    assistant_content.append({
                        "type": "text",
                        "text": block.text
                    })
                elif block.type == "tool_use":
                    has_tool_use = True
                    print(f"\n[Tool Use]: {block.name} - {block.input.get('action', 'N/A')}")
                    assistant_content.append({
                        "type": "tool_use",
                        "id": block.id,
                        "name": block.name,
                        "input": block.input
                    })

            messages.append({"role": "assistant", "content": assistant_content})

            # If no tool use, we're done
            if not has_tool_use:
                final_response = response
                print("\n" + "=" * 60)
                print("Task completed!")
                break

            # Execute tools and collect results
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = self._execute_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result
                    })

                    # Print tool result (truncated for readability)
                    if isinstance(result, dict) and "error" in result:
                        print(f"  [Error]: {result['error']}")
                    elif isinstance(result, str):
                        print(f"  [Result]: {result[:200]}...")

            # Add tool results to messages
            messages.append({"role": "user", "content": tool_results})

            # Update API params with new messages
            api_params["messages"] = messages

        if iteration >= self.max_iterations:
            print("\n" + "=" * 60)
            print("Warning: Maximum iterations reached!")

        return {
            "response": final_response,
            "messages": messages,
            "iterations": iteration
        }

    def _execute_tool(self, tool_name: str, tool_input: Dict[str, Any]) -> Any:
        """
        Execute a tool with the given input.

        Args:
            tool_name: Name of the tool to execute
            tool_input: Input parameters for the tool

        Returns:
            Tool execution result
        """
        tool = self.tools.get(tool_name)
        if not tool:
            return {"error": f"Unknown tool: {tool_name}"}

        try:
            if tool_name == "computer":
                action = tool_input.pop("action")
                return tool.execute(action, **tool_input)
            elif tool_name == "bash":
                return tool.execute(**tool_input)
            elif tool_name == "str_replace_editor":
                return tool.execute(**tool_input)
            else:
                return {"error": f"Tool execution not implemented: {tool_name}"}

        except Exception as e:
            return {"error": f"Tool execution failed: {str(e)}"}


def main():
    """Main entry point for testing the agent loop."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python agent_loop.py '<prompt>'")
        print("Example: python agent_loop.py 'Take a screenshot'")
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])

    # Get display settings from environment
    width = int(os.environ.get("WIDTH", 1024))
    height = int(os.environ.get("HEIGHT", 768))

    # Create and run agent
    agent = ComputerUseAgent(
        display_width=width,
        display_height=height
    )

    result = agent.run(prompt)

    print("\n" + "=" * 60)
    print("FINAL RESULT")
    print("=" * 60)

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"Iterations: {result['iterations']}")
        if result.get("response"):
            for block in result["response"].content:
                if block.type == "text":
                    print(f"\n{block.text}")


if __name__ == "__main__":
    main()
