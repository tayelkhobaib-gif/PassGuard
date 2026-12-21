import streamlit as st

st.set_page_config(
    page_title="PassGuard - Password Strength Analyzer",
    page_icon="🔐",
    layout="centered"
)

# Fresh Light Mint & Emerald Theme (completely different from GradePulse)
st.markdown("""
    <style>
    .stApp {
        background-color: #F4F8F6;
        color: #1E2B27;
    }
    .main-card {
        background-color: #FFFFFF;
        padding: 28px;
        border-radius: 14px;
        border: 1px solid #D5E4DE;
        box-shadow: 0 4px 12px rgba(27, 107, 82, 0.06);
        margin-bottom: 20px;
    }
    .title-text {
        color: #1B6B52;
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .subtitle-text {
        color: #52665F;
        font-size: 16px;
        margin-bottom: 20px;
    }
    .result-box {
        background-color: #ECF4F1;
        padding: 18px;
        border-radius: 10px;
        border-left: 5px solid #1B6B52;
        margin-top: 16px;
        margin-bottom: 16px;
    }
    .stButton > button {
        background-color: #1B6B52;
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: 600;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #14523E;
        color: #FFFFFF;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title-text">🔐 PassGuard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle-text">Check how strong your password is using simple, transparent rules.</div>',
    unsafe_allow_html=True
)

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

        has_upper = False
        has_lower = False
        has_digit = False
        has_symbol = False
        has_space = False

        # Check every character one by one
        for ch in password:
            if ch.isupper():
                has_upper = True
            elif ch.islower():
                has_lower = True
            elif ch.isdigit():
                has_digit = True
            elif ch == " ":
                has_space = True
            else:
                has_symbol = True

        # Simple scoring system (out of 6)
        score = 0

        if length >= 8:
            score += 1
        if length >= 12:
            score += 1
        if has_upper:
            score += 1
        if has_lower:
            score += 1
        if has_digit:
            score += 1
        if has_symbol:
            score += 1

        # Decide strength label and color
        if score <= 2:
            strength = "Weak"
            bar_color = "#C0392B"
            progress_value = 30
            advice_header = "This password can be guessed very easily."
        elif score <= 4:
            strength = "Medium"
            bar_color = "#D9822B"
            progress_value = 65
            advice_header = "Decent start, but you can make it much stronger."
        else:
            strength = "Strong"
            bar_color = "#1B6B52"
            progress_value = 100
            advice_header = "Great job! This password follows strong security habits."

        # Show main verdict
        st.markdown(
            f"""
            <div class="result-box" style="border-left-color: {bar_color};">
                <h3 style="margin:0; color:{bar_color};">Strength: {strength} ({score}/6)</h3>
                <p style="margin:6px 0 0 0; color:#2F3E3A;">{advice_header}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(progress_value)

        # Checklist breakdown
        st.subheader("Security Checklist")

        if length >= 8:
            st.write("✅ At least 8 characters long (Current: " + str(length) + ")")
        else:
            st.write("❌ Shorter than 8 characters (Current: " + str(length) + ")")

        if length >= 12:
            st.write("✅ Extra strong length: 12 or more characters")
        else:
            st.write("ℹ️ Tip: Using 12+ characters makes it much harder to crack")

        if has_upper:
            st.write("✅ Contains uppercase letter (A-Z)")
        else:
            st.write("❌ Missing uppercase letter (A-Z)")

        if has_lower:
            st.write("✅ Contains lowercase letter (a-z)")
        else:
            st.write("❌ Missing lowercase letter (a-z)")

        if has_digit:
            st.write("✅ Contains a number (0-9)")
        else:
            st.write("❌ Missing a number (0-9)")

        if has_symbol:
            st.write("✅ Contains a special symbol (!, @, #, $, etc.)")
        else:
            st.write("❌ Missing a special symbol (!, @, #, $, etc.)")

        if has_space:
            st.write("⚠️ Contains spaces — some websites do not allow spaces in passwords")

st.caption("Note: Your password is checked locally in your session and is not saved anywhere.")
