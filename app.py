import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Price Pulse Monitor", layout="centered")
st.title("Price Pulse Monitor")
st.write("Product Price Drop & Anomaly Tracker")

product = st.text_input("Product Name / ID", value="Product #402")
old_price = st.number_input("Previous Price (₹)", min_value=1.0, value=1000.0, step=10.0)
new_price = st.number_input("Current Price (₹)", min_value=1.0, value=650.0, step=10.0)

if st.button("Check Price Change"):
    diff = new_price - old_price
    pct = (diff / old_price) * 100
    st.caption(f"Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    if pct <= -20.0:
        st.error(f"Alert: Sudden price drop of {abs(pct):.1f}% detected for {product}!")
    elif pct >= 20.0:
        st.warning(f"Alert: Sudden price surge of {pct:.1f}% detected for {product}!")
    else:
        st.success(f"Normal price movement ({pct:+.1f}%) for {product}.")
