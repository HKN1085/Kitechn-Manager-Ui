import streamlit as st

# Set page config
st.set_page_config(page_title="Kitchen Manager", layout="centered")

# Add custom CSS for styling
st.markdown(
    """
    <style>
        /* Center everything */
        .main {
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        /* Greeting text */
        .greeting {
            font-size: 32px;
            font-weight: bold;
            margin-bottom: 30px;
        }
        /* Card styles */
        .card {
            background-color: #f2f2f2;
            border-radius: 12px;
            padding: 25px;
            text-align: center;
            margin: 10px;
            font-size: 20px;
            font-weight: 500;
        }
        .card-container {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin-bottom: 20px;
        }
        .wide-card {
            background-color: #f2f2f2;
            border-radius: 12px;
            padding: 25px;
            text-align: center;
            margin: 10px 0;
            font-size: 20px;
            font-weight: 500;
        }
        /* Bottom navigation bar */
        .navbar {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background-color: #222;
            display: flex;
            justify-content: space-around;
            padding: 15px 0;
        }
        .nav-item {
            color: white;
            font-size: 22px;
            text-decoration: none;
        }
    </style>
""",
    unsafe_allow_html=True,
)

# Greeting
st.markdown('<div class="greeting">Hello, Alice!</div>', unsafe_allow_html=True)

# Placeholder for first big card
st.markdown('<div class="wide-card">[ Kitchen Manager ]</div>', unsafe_allow_html=True)

# Two small cards in a row
st.markdown(
    """
<div class="card-container">
    <div class="card">Pantry<br>Items</div>
    <div class="card">Shopping<br>Deals</div>
</div>
""",
    unsafe_allow_html=True,
)

# Recipes suggestion card
st.markdown('<div class="wide-card">Recipes Suggestion</div>', unsafe_allow_html=True)

# Bottom navigation bar
st.markdown(
    """
<div class="navbar">
    <a href="#" class="nav-item">🏠</a>
    <a href="#" class="nav-item">⬜</a>
    <a href="#" class="nav-item">👤</a>
</div>
""",
    unsafe_allow_html=True,
)
