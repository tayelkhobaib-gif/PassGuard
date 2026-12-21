import streamlit as st
import random

st.set_page_config(
    page_title="PassGuard - Password Strength Analyzer",
    page_icon="🔐",
    layout="centered"
)

# Crisp Editorial Theme: Light Gray Paper, Charcoal Ink & Deep Plum
st.markdown("""
    <style>
    .stApp {
        background-color: #F5F6F8;
        color: #1F242D;
    }
    .main-card {
        background-color: #FFFFFF;
        padding: 28px;
        border-radius: 6px;
        border: 1px solid #D8DCE3;
        border-top: 4px solid #6B2D5C;
        margin-bottom: 20px;
    }
    .title-text {
        color: #1F242D;
        font-size: 34px;
        font-weight: 800;
        letter-spacing: -0.5px;
        margin-bottom: 4px;
    }
    .subtitle-text {
        color: #5C6470;
        font-size: 15px;
        margin-bottom: 22px;
    }
    .result-box {
        background-color: #FAF7F9;
        padding: 18px 20px;
        border-radius: 6px;
        border: 1px solid #E5D9E2;
        border-left: 5px solid #6B2D5C;
        margin-top: 16px;
        margin-bottom: 16px;
    }
    .metric-box {
        background-color: #FFFFFF;
        border: 1px solid #D8DCE3;
        border-radius: 6px;
        padding: 14px 10px;
        text-align: center;
    }
    .metric-number {
        font-size: 26px;
        font-weight: 800;
        color: #6B2D5C;
    }
    .metric-label {
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #5C6470;
    }
    .stButton > button {
        background-color: #6B2D5C;
        color: #FFFFFF;
        border: none;
        border-radius: 6px;
        padding: 11px 24px;
        font-weight: 600;
        letter-spacing: 0.3px;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #522046;
        color: #FFFFFF;
    }
    .stTabs [data-baseweb="tab"] {
        font-weight: 600;
        color: #5C6470;
    }
    .stTabs [aria-selected="true"] {
        color: #6B2D5C !important;
        border-bottom-color: #6B2D5C !important;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title-text">🔐 PassGuard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle-text">Analyze password strength, spot common weaknesses, and generate safer passwords using transparent rules.</div>',
    unsafe_allow_html=True
)

tab1, tab2 = st.tabs(["🔍 Password Analyzer", "⚙️ Strong Password Generator"])

# ==========================================
# TAB 1: PASSWORD ANALYZER
# ==========================================
with tab1:
    st.markdown('<div class="main-card">', unsafe_allow_html=True)

    password = st.text_input("Enter a password to analyze:", type="password", placeholder="Type a password...")
    show_password = st.checkbox("Show password text")

    if show_password and password != "":
        st.caption("Current input: " + password)

    check_button = st.button("Analyze Password")

    st.markdown('</div>', unsafe_allow_html=True)

    if check_button:
        if password == "":
            st.warning("Please type a password first.")
        else:
            length = len(password)
            lower_pass = password.lower()

            upper_count = 0
            lower_count = 0
            digit_count = 0
            symbol_count = 0
            space_count = 0

            # Count each character type one by one
            for ch in password:
                if ch.isupper():
                    upper_count += 1
                elif ch.islower():
                    lower_count += 1
                elif ch.isdigit():
                    digit_count += 1
                elif ch == " ":
                    space_count += 1
                else:
                    symbol_count += 1

            # Check for very common weak passwords
            is_common = False
            if (lower_pass == "123456" or lower_pass == "password" or
                lower_pass == "12345678" or lower_pass == "qwerty" or
                lower_pass == "admin" or lower_pass == "welcome" or
                lower_pass == "pakistan" or lower_pass == "pakistan123" or
                lower_pass == "abc123" or lower_pass == "password123"):
