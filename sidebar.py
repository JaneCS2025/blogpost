from streamlit_option_menu import option_menu
import streamlit as st

with st.sidebar:
    selected = option_menu(
        menu_title="",
        options=["Play", "Leaderboard", "Settings"],
        icons=["dice-5", "trophy", "gear"],
        default_index=0
    )

if selected == "Play":
    st.header("🎲 Slot Machine")

elif selected == "Leaderboard":
    st.header("🏆 Leaderboard")

elif selected == "Settings":
    st.header("⚙️ Settings")