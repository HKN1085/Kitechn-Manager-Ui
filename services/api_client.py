import requests

BASE_URL = "http://127.0.0.1:8000/api"
TOKEN = None  # Will be set after login
import logging
logger = logging.getLogger(__name__)

# --------------------------
# Auth Helpers
# --------------------------
def login(email: str, password: str):
    """
    Login and return token + user info from /users/token.
    """
    global TOKEN
    data = {"username": email, "password": password}
    r = requests.post(
        f"{BASE_URL}/users/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    r.raise_for_status()
    result = r.json()
    TOKEN = result["access_token"]  # store globally
    print(f"✅ Logged in. Token set: {TOKEN[:15]}...")  # Debug helper
    return result  # includes token, expires_at, user


def _auth_headers():
    """Add Authorization header if token exists."""
    if TOKEN:
        return {"Authorization": f"Bearer {TOKEN}"}
    raise RuntimeError("❌ Not authenticated. Call login() first.")


# --------------------------
# Users
# --------------------------
def create_user(name: str, email: str, password: str):
    payload = {"name": name, "email": email, "password": password}
    r = requests.post(f"{BASE_URL}/users", json=payload)
    r.raise_for_status()
    return r.json()


def get_users():
    r = requests.get(f"{BASE_URL}/users", headers=_auth_headers())
    r.raise_for_status()
    return r.json()


# --------------------------
# Pantry - List Items
# --------------------------
def list_pantry_items():
    r = requests.get(f"{BASE_URL}/pantry", headers=_auth_headers())
    r.raise_for_status()
    return r.json()


# --------------------------
# Pantry - Add Single Item
# --------------------------
def add_pantry_item(name: str, quantity: float, unit: str, expiry_date: str):
    payload = {
        "name": name,
        "quantity": quantity,
        "unit": unit,
        "expiry_date": expiry_date,
    }
    r = requests.post(f"{BASE_URL}/pantry", json=payload, headers=_auth_headers())
    r.raise_for_status()
    return r.json()


# --------------------------
# Pantry - Bulk Add (comma-separated input)
# --------------------------
def bulk_add_pantry_items(raw_ingredients: str, expiry_date: str):
    """
    Add multiple pantry items at once.
    `raw_ingredients` example: "Chicken breast (500g), Yogurt (1/2 cup)"
    """
    payload = {
        "raw_ingredients": raw_ingredients,
        "expiry_date": expiry_date,
    }
    r = requests.post(
        f"{BASE_URL}/pantry/bulk_add", json=payload, headers=_auth_headers()
    )
    r.raise_for_status()
    return r.json()


# --------------------------
# Recipes
# --------------------------
def get_recipes():
    r = requests.get(f"{BASE_URL}/recipes", headers=_auth_headers())
    r.raise_for_status()
    return r.json()


def create_recipe(name: str, ingredients: str, instructions: str, tags: str):
    payload = {
        "name": name,
        "ingredients": [i.strip() for i in ingredients.split(",") if i.strip()],
        "instructions": instructions,
        "tags": [t.strip() for t in tags.split(",") if t.strip()],
    }
    r = requests.post(f"{BASE_URL}/recipes", json=payload, headers=_auth_headers())
    r.raise_for_status()
    return r.json()


# --------------------------
# Recipe Suggestions
# --------------------------
def get_recipe_suggestions(food_type: str = None, cuisine: str = None):
    params = {}
    if food_type:
        params["food_type"] = food_type
    if cuisine:
        params["cuisine"] = cuisine

    r = requests.get(f"{BASE_URL}/suggest", params=params, headers=_auth_headers())
    r.raise_for_status()
    return r.json()


# --------------------------
# Recipe Details
# --------------------------
def get_recipe(recipe_id: int):
    """
    Fetch full recipe details by ID from backend.
    """
    print(f"🤖 ML predicted food_type Hemanta backend")
    r = requests.get(f"{BASE_URL}/recipes/{recipe_id}", headers=_auth_headers())
    r.raise_for_status()
    return r.json()


def cook_recipe(recipe_id: int):
    print(f"API Debug: Calling cook_recipe({recipe_id})")  # should print in terminal
    r = requests.post(f"{BASE_URL}/recipes/{recipe_id}/cook", headers=_auth_headers())
    r.raise_for_status()
    return r.json()



def revert_recipe(recipe_id: int):
    r = requests.post(f"{BASE_URL}/recipes/{recipe_id}/revert", headers=_auth_headers())
    r.raise_for_status()
    return r.json()


def list_cooked_recipes():
    r = requests.get(f"{BASE_URL}/recipes/cooked", headers=_auth_headers())
    r.raise_for_status()
    return r.json()

# --------------------------
# Pantry - Update Item
# --------------------------
def update_pantry_item(item_id: int, name: str, quantity: float, unit: str, expiry_date: str):
    payload = {
        "name": name,
        "quantity": quantity,
        "unit": unit,
        "expiry_date": expiry_date,
    }
    r = requests.put(f"{BASE_URL}/pantry/{item_id}", json=payload, headers=_auth_headers())
    r.raise_for_status()
    return r.json()


# --------------------------
# Pantry - Delete Item
# --------------------------
def delete_pantry_item(item_id: int):
    r = requests.delete(f"{BASE_URL}/pantry/{item_id}", headers=_auth_headers())
    r.raise_for_status()
    return True

