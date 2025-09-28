import streamlit as st


def card(title: str, subtitle: str, page: str):
    st.markdown(
        f"""
        <div style="
            background-color:#f2f2f2;
            border-radius:12px;
            padding:20px;
            margin:10px;
            text-align:center;
            cursor:pointer;">
            <strong>{title}</strong><br>
            <small>{subtitle}</small>
        </div>
    """,
        unsafe_allow_html=True,
    )

    if st.button(f"Go to {title}", key=title, use_container_width=True):
        st.switch_page(f"pages/{page}.py")
