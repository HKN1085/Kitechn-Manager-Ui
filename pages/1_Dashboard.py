import streamlit as st
import os
from dotenv import load_dotenv
from streamlit_cookies_manager import EncryptedCookieManager
from components.layout import mobile_style, show_navbar

st.set_page_config(page_title="Dashboard", layout="centered")
mobile_style()

# -----------------------
# Cookie setup
# -----------------------
load_dotenv()
COOKIE_SECRET = os.getenv("COOKIE_SECRET", "fallback-secret")

cookies = EncryptedCookieManager(prefix="kitchen_manager", password=COOKIE_SECRET)
if not cookies.ready():
    st.stop()

# -----------------------
# Restore token + user from cookies if needed
# -----------------------
if "token" not in st.session_state or st.session_state.token is None:
    if cookies.get("token"):
        st.session_state.token = cookies.get("token")
        st.session_state.user = {
            "id": int(cookies.get("user_id")),
            "name": cookies.get("user_name"),
            "email": cookies.get("user_email"),
        }
    else:
        st.warning("⚠️ Please login first.")
        st.switch_page("app.py")

# -----------------------
# Page content
# -----------------------
if st.session_state.user:
    st.markdown(
        f"<h1>👋 Hello, {st.session_state.user['name']}!</h1>", unsafe_allow_html=True
    )

# Cards
st.markdown(
    '<div style="background:#f2f2f2; padding:30px; border-radius:12px; margin:10px 0;">📦 Kitchen Manager</div>',
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    if st.button("🥫 Pantry Items", use_container_width=True):
        st.switch_page("pages/2_Pantry.py")
with col2:
    if st.button("🏷️ Shopping Deals", use_container_width=True):
        st.switch_page("pages/3_Price_Comparison.py")

if st.button("💡 Recipes Suggestion", use_container_width=True):
    st.switch_page("pages/5_Recipes.py")

# -----------------------
# Logout button in header
# -----------------------
if st.button("🚪 Sign Out"):
    st.session_state.token = None
    st.session_state.user = None
    cookies["token"] = ""
    cookies["user_id"] = ""
    cookies["user_name"] = ""
    cookies["user_email"] = ""
    cookies.save()
    st.session_state.auth_mode = "login"
    st.rerun()

# -----------------------
# Navbar
# -----------------------
show_navbar(cookies)
