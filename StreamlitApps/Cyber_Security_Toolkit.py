import streamlit as st
st.set_page_config(
    page_title="Cyber Security Toolkit v1.0",
    page_icon="🔐"
    )
def display_home():
    st.header("🏠 Home")
    st.write(
        "Welcome to Cyber Security Toolkit v1.0."
    )
def display_password():
    st.header ("🔑 Password Strength Checker")
    password = st.text_input(
        "Enter a password",
        type="password"
    )
    if password:
        has_length = len(password) >= 8
        has_upper = any(char.isupper() for char in password)
        has_lower = any(char.islower() for char in password)
        has_number = any(char.isdigit() for char in password)
        has_special = any(not char.isalnum() for char in password)
        st.subheader("Password Checklist")
        st.write(
            f"{'✅' if has_length else '❌'} At least 8 characters"
        )
        st.write(
            f"{'✅' if has_upper else '❌'} Uppercase letter"
        )
        st.write(
            f"{'✅' if has_lower else '❌'} Lowercase letter"
        )
        st.write(
            f"{'✅' if has_number else '❌'} Number"
        )
        st.write(
            f"{'✅' if has_special else '❌'} Special character"
        )
        score = sum([
            has_length,
            has_upper,
            has_lower,
            has_number,
            has_special
        ])
        st.write("--")
        if score <=2:
            st.error("🔴 Weak Password")
        elif score <= 4:
            st.warning("🟡 Medium Password")
        else:
            st.success("🟢 Strong Password")
def display_hash():
    st.header ("#️⃣ Hash Generator")
    st.write("Coming soon...")
def display_log():
    st.header ("📂 Log Analyzer")
    st.write("Coming soon...")
page = st.sidebar.selectbox(
    "Choose a section",
    [
    "🏠 Home",
    "🔑 Password Strength Checker",
    "#️⃣ Hash Generator",
    "📂 Log Analyzer",
    ]
        )    
if page == "🏠 Home":
    display_home()
elif page == "🔑 Password Strength Checker":
    display_password()
elif page == "#️⃣ Hash Generator":
    display_hash()
elif page == "📂 Log Analyzer":
    display_log()