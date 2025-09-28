import streamlit as st

st.title("💰 Price Comparison")

search = st.text_input("Search item")
if search:
    st.subheader(f"Prices for {search}")
    prices = {
        "Blinkit": 45,
        "Zepto": 42,
        "BigBasket": 40,
        "Swiggy Instamart": 47,
    }
    for store, price in prices.items():
        st.write(f"{store}: ₹{price}")
    st.success(f"Best deal: BigBasket ₹{prices['BigBasket']}")
