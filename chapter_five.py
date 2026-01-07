import streamlit as st
import requests
st.title("Chapter Five - Fetching Data from an API")
st.title("Live currency exchange rates")
amount=st.number_input("Enter amount in INR:", min_value=1.0, value=100.0, step=1.0, key="amount_inr")
target_currency = st.selectbox("Select target currency:", options=["USD","EUR","GBP","JPY","AUD","CAD","CHF","CNY","SGD","NZD"], key="target_currency")
if st.button("Convert"):
    url = f"https://api.exchangerate-api.com/v4/latest/INR"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        rates = data.get("rates", {})
        if target_currency in rates:
            converted_amount = amount * rates[target_currency]
            st.success(f"{amount} INR is equal to {converted_amount:.2f} {target_currency}")
        else:
            st.error("Target currency not found in the API response.")
    else:
        st.error("Failed to fetch exchange rates. Please try again later.")