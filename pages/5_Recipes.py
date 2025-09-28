# pages/5_Recipes.py
import streamlit as st
import os
import re
from dotenv import load_dotenv
from streamlit_cookies_manager import EncryptedCookieManager
from components.layout import mobile_style, show_navbar
from services import api_client

st.set_page_config(page_title="Recipes", layout="centered")
mobile_style()

# -----------------------
# Cookie setup
# -----------------------
load_dotenv()
COOKIE_SECRET = os.getenv("COOKIE_SECRET", "fallback-secret")

cookies = EncryptedCookieManager(prefix="kitchen_manager", password=COOKIE_SECRET)
if not cookies.ready():
    st.stop()

# Restore token from cookies if missing in session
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
# Add Recipe (only for admin user_id=2)
# -----------------------
if st.session_state.user and st.session_state.user["id"] == 2:
    with st.expander("➕ Add New Recipe"):
        with st.form("add_recipe_form"):
            name = st.text_input("Recipe Name")
            ingredients = st.text_area("Ingredients (comma-separated)")
            instructions = st.text_area("Instructions (steps separated by new lines)")
            tags = st.text_input("Tags (comma-separated)")
            submitted = st.form_submit_button("Add Recipe")

            if submitted:
                try:
                    api_client.create_recipe(
                        name=name,
                        ingredients=ingredients,
                        instructions=instructions,
                        tags=tags,
                    )
                    st.success(f"✅ Recipe '{name}' added successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Failed to add recipe: {e}")

# -----------------------
# Page content
# -----------------------
st.title("💡 Recipe Suggestions")

col1, col2 = st.columns(2)
food_type = col1.selectbox("Food type", ["auto", "veg", "non-veg"], index=0)
cuisine = col2.text_input("Cuisine filter (optional)")

# 🔄 Fetch suggestions and store in session state
if st.button("🔄 Get Suggestions", use_container_width=True):
    try:
        st.session_state.suggestions = api_client.get_recipe_suggestions(
            food_type=None if food_type == "auto" else food_type,
            cuisine=cuisine or None,
        )
    except Exception as e:
        st.error(f"❌ Something went wrong while fetching recipes: {e}")

# -----------------------
# Always render suggestions if available
# -----------------------
if "suggestions" in st.session_state and st.session_state.suggestions:
    for recipe in st.session_state.suggestions:
        # 🔑 Normalize recipe_id so buttons always work
        recipe_id = recipe.get("id") or recipe.get("recipe_id")

        with st.expander(f"{recipe['name']} ({recipe['match_pct']}% match)"):
            st.write("Tags:", ", ".join(recipe.get("tags", [])))

            # 📝 Show Ingredients
            if recipe.get("ingredients_raw"):
                st.markdown("### 📝 Ingredients")
                for ing in recipe["ingredients_raw"]:
                    st.write(f"- {ing}")

            # 👩‍🍳 Show Instructions
            if recipe.get("instructions"):
                st.markdown("### 👩‍🍳 Instructions")
                steps = recipe["instructions"].split("\n") if isinstance(recipe["instructions"], str) else recipe["instructions"]
                for i, step in enumerate(steps, start=1):
                    step_clean = re.sub(r"^\d+[\).]?\s*", "", step.strip())
                    if step_clean:
                        st.write(f"{i}. {step_clean}")

            # ✅ Pantry match info
            if recipe.get("missing_ingredients"):
                st.write("⚠️ Missing:", ", ".join(recipe["missing_ingredients"]))
            else:
                st.write("✅ All ingredients available")

            # -----------------------
            # 🍳 Cook / ♻️ Revert Buttons with Debug
            # -----------------------
            colA, colB = st.columns(2)

            if colA.button(f"🍳 Cook {recipe['name']}", key=f"cook_{recipe_id}"):
                st.write(f"👉 DEBUG: Cook button clicked for recipe_id={recipe_id}")
                try:
                    resp = api_client.cook_recipe(recipe_id)
                    st.success(f"✅ Cooked {recipe['name']}! Pantry updated.")
                    st.json(resp)  # Show backend response
                except Exception as e:
                    st.error(f"❌ Failed to cook: {e}")
                    st.exception(e)

            if colB.button(f"♻️ Revert {recipe['name']}", key=f"revert_{recipe_id}"):
                st.write(f"👉 DEBUG: Revert button clicked for recipe_id={recipe_id}")
                try:
                    resp = api_client.revert_recipe(recipe_id)
                    st.success(f"✅ Reverted {recipe['name']}! Pantry restored.")
                    st.json(resp)
                except Exception as e:
                    st.error(f"❌ Failed to revert: {e}")
                    st.exception(e)

# -----------------------
# Navbar with logout
# -----------------------
show_navbar(cookies)