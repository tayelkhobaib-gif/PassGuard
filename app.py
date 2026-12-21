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
                       is_common = True

            # Check for repeated identical characters (example: "aaa" or "111")
            has_repeat = False
            for i in range(length - 2):
                if password[i] == password[i + 1] and password[i + 1] == password[i + 2]:
                    has_repeat = True

            # Scoring system (out of 7)
            score = 0
            if length >= 8:
                score += 1
            if length >= 12:
                score += 1
            if upper_count > 0:
                score += 1
            if lower_count > 0:
                score += 1
            if digit_count > 0:
                score += 1
            if symbol_count > 0:
                score += 1
            if not is_common and not has_repeat:
                score += 1

            # Penalty if it's a very common password
            if is_common:
                score = 1

            # Strength label, color, and crack time estimate
            if score <= 2:
                strength = "Weak"
                bar_color = "#C0392B"
                progress_value = 25
                crack_time = "Instantly to a few seconds"
                advice_header = "This password is very easy to guess or crack."
            elif score <= 4:
                strength = "Medium"
                bar_color = "#D9822B"
                progress_value = 60
                crack_time = "A few hours to a few days"
                advice_header = "Decent start, but adding length and variety will make it much safer."
            elif score <= 6:
                strength = "Strong"
                bar_color = "#6B2D5C"
                progress_value = 85
                crack_time = "Several months to years"
                advice_header = "Good password! It meets most security best practices."
            else:
                strength = "Very Strong"
                bar_color = "#4A1C40"
                progress_value = 100
                crack_time = "Centuries+"
                advice_header = "Excellent! This password is strong and hard to guess."

            # Main Verdict Card
            st.markdown(
                f"""
                <div class="result-box" style="border-left-color: {bar_color};">
                    <h3 style="margin:0; color:{bar_color};">Strength: {strength} ({score}/7)</h3>
                    <p style="margin:6px 0 4px 0; color:#1F242D;">{advice_header}</p>
                    <p style="margin:0; color:#5C6470; font-size:14px;"><strong>Estimated crack time:</strong> {crack_time}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.progress(progress_value)

            # Character Breakdown Boxes
            st.subheader("Character Breakdown")
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                st.markdown(f'<div class="metric-box"><div class="metric-number">{upper_count}</div><div class="metric-label">Uppercase</div></div>', unsafe_allow_html=True)
            with c2:
                st.markdown(f'<div class="metric-box"><div class="metric-number">{lower_count}</div><div class="metric-label">Lowercase</div></div>', unsafe_allow_html=True)
            with c3:
                st.markdown(f'<div class="metric-box"><div class="metric-number">{digit_count}</div><div class="metric-label">Numbers</div></div>', unsafe_allow_html=True)
            with c4:
                st.markdown(f'<div class="metric-box"><div class="metric-number">{symbol_count}</div><div class="metric-label">Symbols</div></div>', unsafe_allow_html=True)

            # Security Checklist
            st.subheader("Security Checklist")
            if is_common:
                st.error("⚠️ This is a very common password that hackers try first.")
            if has_repeat:
                st.warning("⚠️ Contains 3 or more repeated characters in a row (like 'aaa' or '111').")
            if space_count > 0:
                st.info("ℹ️ Contains spaces — some websites do not allow spaces in passwords.")

            if length >= 8:
                st.write("✅ At least 8 characters long (Length: " + str(length) + ")")
            else:
                st.write("❌ Too short — use at least 8 characters (Current: " + str(length) + ")")

            if length >= 12:
                st.write("✅ Great length: 12 or more characters")
            else:
                st.write("ℹ️ Tip: Aim for 12+ characters for extra protection")

            if upper_count > 0:
                st.write("✅ Contains uppercase letters (A-Z)")
            else:
                st.write("❌ Add at least one uppercase letter (A-Z)")

            if lower_count > 0:
                st.write("✅ Contains lowercase letters (a-z)")
            else:
                st.write("❌ Add at least one lowercase letter (a-z)")

            if digit_count > 0:
                st.write("✅ Contains numbers (0-9)")
            else:
                st.write("❌ Add at least one number (0-9)")

            if symbol_count > 0:
                st.write("✅ Contains special symbols (!, @, #, $, etc.)")
            else:
                st.write("❌ Add at least one special symbol (!, @, #, $)")

            # Downloadable Report (does NOT include the actual password for safety)
            report_text = (
                "PassGuard Security Report\n"
                "=========================\n"
                f"Strength Rating: {strength} ({score}/7)\n"
                f"Estimated Crack Time: {crack_time}\n"
                f"Total Length: {length}\n"
                f"Uppercase Letters: {upper_count}\n"
                f"Lowercase Letters: {lower_count}\n"
                f"Numbers: {digit_count}\n"
                f"Special Symbols: {symbol_count}\n"
                f"Common Password Detected: {is_common}\n"
                f"Repeated Characters Detected: {has_repeat}\n"
                "\nNote: For your security, the actual password is not saved in this report."
            )

            st.download_button(
                label="📄 Download Security Report (.txt)",
                data=report_text,
                file_name="passguard_report.txt",
                mime="text/plain"
            )

# ==========================================
# TAB 2: STRONG PASSWORD GENERATOR
# ==========================================
with tab2:
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.subheader("Generate a Strong Password")

    gen_length = st.selectbox("Choose password length:", [8, 10, 12, 14, 16, 20], index=2)
    use_upper = st.checkbox("Include Uppercase (A-Z)", value=True)
    use_lower = st.checkbox("Include Lowercase (a-z)", value=True)
    use_digits = st.checkbox("Include Numbers (0-9)", value=True)
    use_symbols = st.checkbox("Include Symbols (!@#$%^&*)", value=True)

    gen_button = st.button("Generate Password")

    if gen_button:
        characters = ""
        if use_upper:
            characters += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if use_lower:
            characters += "abcdefghijklmnopqrstuvwxyz"
        if use_digits:
            characters += "0123456789"
        if use_symbols:
            characters += "!@#$%^&*()-_=+"

        if characters == "":
            st.warning("Please select at least one character type.")
        else:
            new_password = ""
            for i in range(gen_length):
                new_password += random.choice(characters)

            st.success("Your new password is ready:")
            st.code(new_password, language="text")
            st.caption("Tip: Copy this password and store it in a trusted password manager.")

    st.markdown('</div>', unsafe_allow_html=True)

st.caption("Note: Your password is checked locally in your session and is never saved or sent anywhere.")
