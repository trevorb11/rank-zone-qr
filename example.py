#!/usr/bin/env python3
"""
Example usage of Claude Computer Use Agent.

This script demonstrates how to use the computer use agent
programmatically with various example tasks.
"""

import os
from agent_loop import ComputerUseAgent


def example_screenshot():
    """Example: Take a screenshot of the desktop."""
    print("\n" + "="*60)
    print("Example 1: Take a Screenshot")
    print("="*60)

    agent = ComputerUseAgent()
    result = agent.run("Take a screenshot of the desktop")

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"✓ Task completed in {result['iterations']} iterations")


def example_file_creation():
    """Example: Create a text file."""
    print("\n" + "="*60)
    print("Example 2: Create a Text File")
    print("="*60)

    agent = ComputerUseAgent()
    result = agent.run(
        "Create a file called hello.txt on the desktop with the content 'Hello from Claude!'"
    )

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"✓ Task completed in {result['iterations']} iterations")


def example_bash_command():
    """Example: Execute a bash command."""
    print("\n" + "="*60)
    print("Example 3: List Files")
    print("="*60)

    agent = ComputerUseAgent()
    result = agent.run(
        "List all files in the home directory and tell me how many there are"
    )

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"✓ Task completed in {result['iterations']} iterations")


def example_web_automation():
    """Example: Web automation task."""
    print("\n" + "="*60)
    print("Example 4: Web Automation")
    print("="*60)

    agent = ComputerUseAgent()
    result = agent.run(
        "Open Firefox and navigate to wikipedia.org. Take a screenshot of the homepage."
    )

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"✓ Task completed in {result['iterations']} iterations")


def example_with_thinking():
    """Example: Complex task with thinking enabled."""
    print("\n" + "="*60)
    print("Example 5: Complex Task with Thinking")
    print("="*60)

    agent = ComputerUseAgent()
    result = agent.run(
        user_prompt="Create a simple Python script that prints 'Hello, World!' and save it on the desktop",
        system_prompt="You are a helpful coding assistant. Always verify your work by taking screenshots.",
        enable_thinking=True,
        thinking_budget=2048
    )

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"✓ Task completed in {result['iterations']} iterations")

        # Print thinking if available
        if result.get("response"):
            for block in result["response"].content:
                if block.type == "thinking":
                    print("\n--- Claude's Thinking ---")
                    print(block.thinking[:500] + "..." if len(block.thinking) > 500 else block.thinking)


def example_custom_system_prompt():
    """Example: Using a custom system prompt."""
    print("\n" + "="*60)
    print("Example 6: Custom System Prompt")
    print("="*60)

    custom_prompt = """
    You are an expert at file organization.
    Always create organized directory structures.
    Use descriptive filenames.
    Verify your work by listing the created files.
    """

    agent = ComputerUseAgent()
    result = agent.run(
        user_prompt="Create a project folder structure for a Python web application",
        system_prompt=custom_prompt
    )

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"✓ Task completed in {result['iterations']} iterations")


def main():
    """Run all examples."""
    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("\nPlease set your API key:")
        print("  export ANTHROPIC_API_KEY=your_key_here")
        return

    print("\n" + "="*60)
    print("Claude Computer Use - Example Usage")
    print("="*60)

    # Run examples
    examples = [
        ("Screenshot", example_screenshot),
        ("File Creation", example_file_creation),
        ("Bash Command", example_bash_command),
        ("Web Automation", example_web_automation),
        ("Thinking", example_with_thinking),
        ("Custom System Prompt", example_custom_system_prompt),
    ]

    print("\nAvailable examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")

    print("\nEnter example number to run (or 'all' to run all, 'q' to quit): ", end="")

    try:
        choice = input().strip().lower()

        if choice == 'q':
            print("Goodbye!")
            return

        if choice == 'all':
            for name, func in examples:
                func()
        else:
            index = int(choice) - 1
            if 0 <= index < len(examples):
                examples[index][1]()
            else:
                print("Invalid choice")

    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"\nError: {e}")

    print("\n" + "="*60)
    print("Examples complete!")
    print("="*60)


if __name__ == "__main__":
    main()
