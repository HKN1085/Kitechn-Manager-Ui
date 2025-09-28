import streamlit as st


def mobile_style():
    st.markdown(
        """
    <style>
        /* Hide Streamlit sidebar completely */
        section[data-testid="stSidebar"] {display: none;}
        div[data-testid="stToolbar"] {display: none;} /* top hamburger menu */

        /* Center main content for mobile */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 5rem; /* space for bottom nav */
            max-width: 500px; /* limit width like mobile */
            margin: auto;
        }

        /* Style Streamlit buttons in navbar */
        .stButton>button {
            width: 100%;
            height: 50px;
            border-radius: 10px;
            font-size: 22px;
            background-color: #222;
            color: white;
        }
        .stButton>button:hover {
            background-color: #444;
        }
    </style>
    """,
        unsafe_allow_html=True,
    )


def show_navbar(cookies):
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("🏠"):
            st.switch_page("pages/1_Dashboard.py")

    with col2:
        if st.button("🥫"):
            st.switch_page("pages/2_Pantry.py")

    with col3:
        if st.button("👩‍🍳"):
            st.switch_page("pages/5_Recipes.py")

    with col4:
        if st.button("🚪"):
            # --- Logout handler ---
            st.session_state.token = None
            st.session_state.user = None

            # Clear cookies (passed from app.py)
            cookies["token"] = ""
            cookies["user_id"] = ""
            cookies["user_name"] = ""
            cookies["user_email"] = ""
            cookies.save()

            st.session_state.auth_mode = "login"
            st.rerun()
