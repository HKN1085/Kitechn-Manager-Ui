# pages/6_Checkout.py
import streamlit as st
from datetime import date
from components.layout import mobile_style, show_navbar
from services import api_client
from streamlit_cookies_manager import EncryptedCookieManager
import os
from dotenv import load_dotenv

st.set_page_config(page_title="Checkout", layout="centered")
mobile_style()

# -----------------------
# Cookie setup
# -----------------------
load_dotenv()
COOKIE_SECRET = os.getenv("COOKIE_SECRET", "fallback-secret")
cookies = EncryptedCookieManager(prefix="kitchen_manager", password=COOKIE_SECRET)
if not cookies.ready():
    st.stop()

if "token" not in st.session_state or st.session_state.token is None:
    if cookies.get("token"):
        st.session_state.token = cookies.get("token")
    else:
        st.warning("⚠️ Please login first.")
        st.switch_page("app.py")

st.title("🛒 Checkout")

# -----------------------
# Load pantry and filter expired/zero items
# -----------------------
try:
    pantry_items = api_client.list_pantry_items()
    today = date.today()

    expired_or_empty = [
        item for item in pantry_items
        if float(item.get("quantity") or 0) <= 0 or
           (item.get("expiry_date") and date.fromisoformat(item["expiry_date"]) <= today)
    ]

    if not expired_or_empty:
        st.info("✅ All pantry items are in good shape. Nothing to checkout!")
    else:
        st.subheader("Items in cart:")
        for item in expired_or_empty:
            st.markdown(
                f"""
                <div style="padding:10px; border:1px solid #e5e5e5; 
                            border-radius:8px; margin-bottom:6px; 
                            background-color:#fafafa;">
                    <b>{item['name'].capitalize()}</b><br>
                    {item['quantity']} {item['unit']} 
                    <span style="color: gray; font-size: 12px;">
                    (exp: {item['expiry_date']})
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # -----------------------
        # Vendor choice
        # -----------------------
        vendors = ["Blinkit", "Zepto", "BigBasket"]
        choice = st.radio("Choose Vendor", vendors)

        # -----------------------
        # Place Order
        # -----------------------
        if st.button("📦 Place Order", use_container_width=True):
            order_payload = {
                "vendor": choice,
                "items": [
                    {"name": item["name"], "quantity": item["quantity"], "unit": item["unit"]}
                    for item in expired_or_empty
                ]
            }

            vendor_urls = {
                "Blinkit": "https://blinkit.com/search?q=",
                "Zepto": "https://www.zeptonow.com/search?q=",
                "BigBasket": "https://www.bigbasket.com/ps/?q=",
            }

            base_url = vendor_urls.get(choice, "https://google.com/search?q=")

            # combine items into one query
            query = "+".join([item["name"].replace(" ", "+") for item in expired_or_empty])
            redirect_url = f"{base_url}{query}"

            st.success(f"✅ Order placed with {choice} for {len(expired_or_empty)} item(s)!")
            st.json(order_payload)

            # clickable redirect link
            st.markdown(f"[👉 Continue to {choice}]({redirect_url})", unsafe_allow_html=True)

except Exception as e:
    st.error(f"❌ Failed to load pantry: {e}")

# -----------------------
# Navbar
# -----------------------
show_navbar(cookies)