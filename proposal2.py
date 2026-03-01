import streamlit as st
import time

# Page Configuration
st.set_page_config(page_title="A Special Message", page_icon="❤️")

# Styling for the Heart and Colors
st.markdown("""
    <style>
    .main {
        background-color: #fff5f5;
    }
    .heart {
        color: #ff4b4b;
        font-size: 100px;
        text-align: center;
    }
    .romantic-text {
        font-family: 'Courier New', Courier, monospace;
        font-size: 24px;
        text-align: center;
        color: #4a4a4a;
    }
    </style>
    """, unsafe_allow_html=True)

# App Content
st.title("For Someone Special... ✨")

if 'step' not in st.session_state:
    st.session_state.step = 0

if st.session_state.step == 0:
    if st.button("Click to Initialize Love.exe"):
        st.session_state.step = 1
        st.rerun()

if st.session_state.step >= 1:
    st.write("### Analyzing Connection...")
    progress_bar = st.progress(0)
    for percent_complete in range(100):
        time.sleep(0.02)
        progress_bar.progress(percent_complete + 1)
    st.success("Compatibility: 100% (Infinite)")
    
    time.sleep(1)
    st.markdown("<div class='romantic-text'>Through every line of code and every heartbeat...</div>", unsafe_allow_html=True)
    time.sleep(1)
    st.markdown("<div class='romantic-text'>You are the only 'constant' in my life.</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='heart'>❤️</div>", unsafe_allow_html=True)
    
    # The Big Question
    answer = st.radio("Will you be mine forever?", ("Select an option", "Yes", "Maybe (But actually Yes)"))

    if answer == "Yes":
        st.balloons()
        st.header("She said YES! 💍")
        st.write("I promise to love you more than Python loves indentation!")
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHJqZ3R4bmZ4bmZ4bmZ4bmZ4bmZ4bmZ4bmZ4bmZ4bmZ4bmZ4JmVwPXYxX2ludGVybmFsX2dpZl9ieV9pZCZjdD1n/KzDGR621ogqP7Sre2N/giphy.gif")
