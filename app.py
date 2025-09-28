import streamlit as st

st.set_page_config(page_title="Kitchen Manager", page_icon="🍲", layout="centered")


import os
from dotenv import load_dotenv
from streamlit_cookies_manager import EncryptedCookieManager
from services import api_client
from components.layout import mobile_style, show_navbar

# -----------------------
# Mobile styling
# -----------------------
mobile_style()

# -----------------------
# Load environment
# -----------------------
load_dotenv()
COOKIE_SECRET = os.getenv("COOKIE_SECRET", "fallback-secret")

# -----------------------
# Cookie setup
# -----------------------
cookies = EncryptedCookieManager(prefix="kitchen_manager", password=COOKIE_SECRET)
if not cookies.ready():
    st.stop()

# -----------------------
# Session State Init
# -----------------------
if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None
if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "login"

# -----------------------
# Logout handler
# -----------------------
if st.query_params.get("logout") == "1":
    st.session_state.token = None
    st.session_state.user = None
    cookies["token"] = ""
    cookies["user_id"] = ""
    cookies["user_name"] = ""
    cookies["user_email"] = ""
    cookies.save()
    st.session_state.auth_mode = "login"
    st.query_params.clear()
    st.rerun()

# -----------------------
# Auth Flow
# -----------------------
if st.session_state.token is None:
    if st.session_state.auth_mode == "login":
        st.subheader("🔑 Login")
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
            if submitted:
                try:
                    login_response = api_client.login(email, password)
                    if login_response:
                        st.session_state.token = login_response["access_token"]
                        st.session_state.user = login_response["user"]

                        cookies["token"] = st.session_state.token
                        cookies["user_id"] = str(st.session_state.user["id"])
                        cookies["user_name"] = st.session_state.user["name"]
                        cookies["user_email"] = st.session_state.user["email"]
                        cookies.save()

                        st.success(f"Welcome {st.session_state.user['name']}!")
                        st.switch_page("pages/5_Recipes.py")
                except Exception as e:
                    st.error(f"Login failed: {e}")

        st.button(
            "New user? Sign up here",
            on_click=lambda: st.session_state.update(auth_mode="signup"),
        )

    elif st.session_state.auth_mode == "signup":
        st.subheader("🆕 Sign Up")
        with st.form("signup_form"):
            name = st.text_input("Name")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Create Account")
            if submitted:
                try:
                    api_client.create_user(name, email, password)
                    st.success("✅ Account created! Please log in.")
                    st.session_state.auth_mode = "login"
                    st.rerun()
                except Exception as e:
                    st.error(f"Sign Up failed: {e}")

        st.button(
            "Already have an account? Login",
            on_click=lambda: st.session_state.update(auth_mode="login"),
        )

# -----------------------
# Already logged in
# -----------------------
else:
    st.switch_page("pages/5_Recipes.py")

show_navbar(cookies)
