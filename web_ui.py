"""Streamlit web interface for Claude Computer Use."""

import streamlit as st
import os
from agent_loop import ComputerUseAgent


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Claude Computer Use",
        page_icon="🖥️",
        layout="wide"
    )

    st.title("🖥️ Claude Computer Use Demo")
    st.markdown("""
    This interface allows you to interact with Claude's computer use capabilities.
    Claude can control the desktop environment, execute commands, and manipulate files.
    """)

    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        # API Key input
        api_key = st.text_input(
            "Anthropic API Key",
            type="password",
            value=os.environ.get("ANTHROPIC_API_KEY", ""),
            help="Your Anthropic API key"
        )

        # Model selection
        model = st.selectbox(
            "Model",
            ["claude-sonnet-4-5", "claude-opus-4"],
            help="Select the Claude model to use"
        )

        # Display settings
        st.subheader("Display Settings")
        width = st.number_input("Width (px)", min_value=800, max_value=1920, value=1024)
        height = st.number_input("Height (px)", min_value=600, max_value=1080, value=768)

        # Advanced settings
        with st.expander("Advanced Settings"):
            max_iterations = st.number_input(
                "Max Iterations",
                min_value=1,
                max_value=50,
                value=20,
                help="Maximum number of agent loop iterations"
            )

            enable_thinking = st.checkbox(
                "Enable Thinking",
                value=True,
                help="Show Claude's reasoning process (Claude 3.7+ only)"
            )

            thinking_budget = st.number_input(
                "Thinking Budget",
                min_value=256,
                max_value=4096,
                value=1024,
                help="Token budget for thinking"
            )

        # Connection status
        st.divider()
        if api_key:
            st.success("✅ API Key configured")
        else:
            st.error("❌ API Key required")

    # Main content area
    col1, col2 = st.columns([2, 1])

    with col1:
        st.header("💬 Conversation")

        # Initialize session state for conversation history
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Display conversation history
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.write(msg["content"])
            elif msg["role"] == "assistant":
                with st.chat_message("assistant"):
                    st.write(msg["content"])
            elif msg["role"] == "thinking":
                with st.expander("🤔 Claude's Thinking"):
                    st.write(msg["content"])

        # User input
        user_prompt = st.chat_input("What would you like Claude to do?")

        if user_prompt:
            if not api_key:
                st.error("Please provide an API key in the sidebar")
                return

            # Add user message to history
            st.session_state.messages.append({
                "role": "user",
                "content": user_prompt
            })

            # Display user message
            with st.chat_message("user"):
                st.write(user_prompt)

            # Run agent loop
            with st.spinner("Claude is working..."):
                try:
                    # Set API key in environment
                    os.environ["ANTHROPIC_API_KEY"] = api_key

                    # Create agent
                    agent = ComputerUseAgent(
                        api_key=api_key,
                        model=model,
                        display_width=int(width),
                        display_height=int(height),
                        max_iterations=int(max_iterations)
                    )

                    # Run the task
                    result = agent.run(
                        user_prompt=user_prompt,
                        enable_thinking=enable_thinking,
                        thinking_budget=int(thinking_budget)
                    )

                    # Process results
                    if result.get("error"):
                        st.error(f"Error: {result['error']}")
                    else:
                        # Extract thinking and text responses
                        thinking_blocks = []
                        text_blocks = []

                        if result.get("response"):
                            for block in result["response"].content:
                                if block.type == "thinking":
                                    thinking_blocks.append(block.thinking)
                                elif block.type == "text":
                                    text_blocks.append(block.text)

                        # Display thinking if available
                        if thinking_blocks and enable_thinking:
                            thinking_content = "\n\n".join(thinking_blocks)
                            st.session_state.messages.append({
                                "role": "thinking",
                                "content": thinking_content
                            })
                            with st.expander("🤔 Claude's Thinking"):
                                st.write(thinking_content)

                        # Display response text
                        if text_blocks:
                            response_text = "\n\n".join(text_blocks)
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": response_text
                            })
                            with st.chat_message("assistant"):
                                st.write(response_text)
                        else:
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": "Task completed successfully."
                            })
                            with st.chat_message("assistant"):
                                st.write("Task completed successfully.")

                        # Show iteration count
                        st.info(f"Completed in {result['iterations']} iteration(s)")

                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

    with col2:
        st.header("ℹ️ Information")

        st.markdown("""
        ### Available Actions

        Claude can perform these actions:
        - 📸 Take screenshots
        - 🖱️ Click, drag, and move mouse
        - ⌨️ Type text and press keys
        - 📜 Scroll in any direction
        - 💻 Execute bash commands
        - 📝 Edit text files

        ### Example Prompts

        Try asking Claude to:
        - "Take a screenshot"
        - "Open Firefox and search for Python tutorials"
        - "Create a text file on the desktop"
        - "List files in the home directory"

        ### Security Notice

        ⚠️ This is a beta feature. The computer use tool has access to:
        - The virtual desktop environment
        - File system operations
        - Command execution

        Only use this in a secure, isolated environment.
        """)

        # Clear conversation button
        if st.button("🗑️ Clear Conversation", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        # Display stats
        st.divider()
        st.metric("Messages", len(st.session_state.messages))


if __name__ == "__main__":
    main()
