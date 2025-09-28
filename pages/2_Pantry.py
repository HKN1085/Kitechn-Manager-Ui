import streamlit as st
from datetime import date
from components.layout import mobile_style, show_navbar
from services import api_client
from streamlit_cookies_manager import EncryptedCookieManager
import os
from dotenv import load_dotenv

st.set_page_config(page_title="Pantry Items", layout="centered")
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

st.title("🥫 Pantry Items")

# -----------------------
# Show existing pantry
# -----------------------
try:
    items = api_client.list_pantry_items()
    if not items:
        st.info("📭 Your pantry is empty. Add some items below!")
    else:
        for item in items:
            col1, col2, col3 = st.columns([6, 1, 1])
            with col1:
                st.markdown(
                    f"""
                    <div style="padding:12px; border:1px solid #e5e5e5; 
                                border-radius:10px; margin-bottom:10px; 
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
            with col2:
                if st.button("✏️", key=f"edit_{item['id']}"):
                    st.session_state["edit_item"] = item
            with col3:
                if st.button("🗑️", key=f"delete_{item['id']}"):
                    try:
                        api_client.delete_pantry_item(item["id"])
                        st.success(f"Deleted {item['name']}")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Failed to delete: {e}")

        # Handle edit mode
        if "edit_item" in st.session_state:
            edit_item = st.session_state["edit_item"]
            st.subheader(f"✏️ Edit {edit_item['name']}")
            with st.form("edit_form"):
                new_qty = st.text_input("Quantity", value=str(edit_item["quantity"]))
                new_unit = st.text_input("Unit", value=edit_item["unit"])
                new_exp = st.date_input(
                    "Expiry Date", value=date.fromisoformat(edit_item["expiry_date"])
                )
                save_btn = st.form_submit_button("✅ Save Changes")

                if save_btn:
                    try:
                        api_client.update_pantry_item(
                            edit_item["id"],
                            edit_item["name"],
                            new_qty,
                            new_unit,
                            str(new_exp),
                        )
                        st.success("Item updated!")
                        st.session_state.pop("edit_item")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Failed to update: {e}")

except Exception as e:
    st.error(f"❌ Failed to load pantry: {e}")

# -----------------------
# Add Pantry Items (Single + Bulk)
# -----------------------
st.markdown("---")
st.subheader("➕ Add Pantry Items")

tab1, tab2 = st.tabs(["Single Item", "Bulk Add"])

with tab1:
    with st.form("add_single_item"):
        name = st.text_input("Ingredient Name")
        quantity = st.number_input("Quantity", min_value=0.0, step=0.1)
        unit = st.text_input("Unit (e.g., g, ml, pcs)", value="g")
        expiry = st.date_input("Expiry Date", value=date.today())
        add_btn = st.form_submit_button("✅ Add Item")

        if add_btn:
            try:
                api_client.add_pantry_item(name, quantity, unit, str(expiry))
                st.success(f"Added {name} ({quantity} {unit})")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Failed to add item: {e}")

with tab2:
    with st.form("bulk_add_items"):
        raw_input = st.text_area(
            "Ingredients (comma-separated)",
            placeholder="Example: Chicken breast (500g), Yogurt (1/2 cup), Lemon juice (2 tbsp)"
        )
        expiry_date = st.date_input("Expiry Date", value=date.today())
        bulk_btn = st.form_submit_button("✅ Add Items")

        if bulk_btn:
            try:
                added = api_client.bulk_add_pantry_items(raw_input, str(expiry_date))
                st.success(f"✅ Added {len(added)} pantry items!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Failed to add items: {e}")

# -----------------------
# Navbar with logout
# -----------------------
show_navbar(cookies)