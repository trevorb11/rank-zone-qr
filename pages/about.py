"""About Rank Zone page."""

import streamlit as st


def main():
    """About Rank Zone page content."""
    st.set_page_config(
        page_title="About Rank Zone",
        page_icon="🎮",
        layout="wide"
    )

    # Header section
    st.title("🎮 About Rank Zone")

    st.markdown("---")

    # Main content in columns for better layout
    col1, col2 = st.columns([2, 1])

    with col1:
        # What is Rank Zone
        st.header("What is Rank Zone?")
        st.markdown("""
        **Rank Zone** is an AI-powered competitive gaming assistant that helps players
        track, analyze, and improve their performance across their favorite competitive games.

        Built on cutting-edge AI technology, Rank Zone leverages Claude's advanced computer
        use capabilities to interact with games, capture gameplay data, and provide
        actionable insights that help you climb the ranks.

        Whether you're grinding ranked matches in your favorite FPS, climbing the ladder
        in a MOBA, or competing in fighting games, Rank Zone is your intelligent companion
        for competitive success.
        """)

        st.markdown("---")

        # Why was it built
        st.header("Why Was Rank Zone Built?")
        st.markdown("""
        Competitive gaming is more than just a hobby—it's a passion that drives millions
        of players to push their limits and strive for excellence. However, improving at
        competitive games can be challenging:

        - **Data overload**: Games provide tons of stats, but making sense of them is hard
        - **Time constraints**: Not everyone has hours to review VODs and analyze gameplay
        - **Skill plateaus**: Players often hit walls without knowing what to improve
        - **Scattered tools**: Tracking progress across multiple games is fragmented

        **Rank Zone was built to solve these problems.**

        We created Rank Zone because we believe every competitive player deserves access
        to intelligent analysis tools that were previously only available to professional
        esports teams. By harnessing the power of AI, we've made advanced performance
        tracking and improvement recommendations accessible to everyone.
        """)

        st.markdown("---")

        # How it helps
        st.header("How Rank Zone Helps Competitive Gamers")

        st.subheader("🎯 Performance Tracking")
        st.markdown("""
        Rank Zone automatically captures and tracks your competitive stats, win rates,
        and ranking progression over time. No more manual spreadsheets or jumping between
        different stat-tracking websites.
        """)

        st.subheader("📊 Intelligent Analysis")
        st.markdown("""
        Our AI doesn't just show you numbers—it interprets them. Rank Zone identifies
        patterns in your gameplay, highlights your strengths, and pinpoints areas where
        small improvements can lead to big rank gains.
        """)

        st.subheader("💡 Personalized Recommendations")
        st.markdown("""
        Based on your unique playstyle and performance data, Rank Zone provides tailored
        advice on what to focus on next. Whether it's improving your aim, game sense,
        or champion pool, you'll always know your next step.
        """)

        st.subheader("🤖 AI-Powered Automation")
        st.markdown("""
        Powered by Claude's computer use capabilities, Rank Zone can interact with your
        desktop environment to automate tedious tasks like capturing screenshots,
        organizing replays, and extracting match data—so you can focus on what matters:
        playing and improving.
        """)

        st.subheader("🏆 Goal Setting & Progress")
        st.markdown("""
        Set your ranking goals and track your journey toward them. Rank Zone celebrates
        your milestones and keeps you motivated through the grind. Because climbing the
        ladder should feel rewarding at every step.
        """)

    with col2:
        # Side panel with quick facts
        st.markdown("### Quick Facts")

        st.info("""
        **Version**: 1.0
        **Platform**: Desktop (Web UI)
        **AI Backend**: Claude by Anthropic
        """)

        st.markdown("### Key Features")
        st.markdown("""
        - AI-powered analysis
        - Multi-game support
        - Automated stat tracking
        - Desktop integration
        - Progress visualization
        - Personalized coaching
        """)

        st.markdown("### Powered By")
        st.markdown("""
        Rank Zone is built using:
        - **Claude AI** - Advanced reasoning
        - **Computer Use** - Desktop automation
        - **Streamlit** - Modern web interface
        """)

        st.markdown("---")

        st.markdown("### Get Started")
        st.markdown("""
        Ready to climb the ranks? Head back to the main page and start tracking
        your competitive journey today!
        """)

        # Navigation back to main app
        if st.button("🎮 Go to Rank Zone", use_container_width=True):
            st.switch_page("web_ui.py")

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Built with passion for competitive gamers everywhere.</p>
        <p>Rank Zone - Your AI Companion for Competitive Gaming</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
