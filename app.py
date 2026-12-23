import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("best_purchase_model.pkl")

# Application title
st.title("E-Commerce Customer Purchase Prediction")

st.write("Enter customer details to predict purchase.")

# Customer inputs
age = st.number_input("Age", min_value=18, max_value=100, value=25)

gender = st.selectbox("Gender", ["Male", "Female"])

device = st.selectbox("Device Type", ["Mobile", "Desktop", "Tablet"])

traffic = st.selectbox(
    "Traffic Source", ["Google", "Social Media", "Direct", "Email"]
)

pages = st.number_input("Pages Viewed", min_value=0, value=10)

minutes = st.number_input("Browsing Minutes", min_value=0, value=15)

products = st.number_input("Products Viewed", min_value=0, value=5)

cart = st.number_input("Cart Items", min_value=0, value=2)

orders = st.number_input("Previous Orders", min_value=0, value=3)

discount = st.selectbox("Discount Used", ["Yes", "No"])

membership = st.selectbox("Membership", ["Gold", "Silver", "Bronze"])

# Prediction button
if st.button("Predict Purchase"):

    new_customer = pd.DataFrame({
        "Age": [age],
        "Gender": [gender],
        "DeviceType": [device],
        "TrafficSource": [traffic],
        "PagesViewed": [pages],
        "BrowsingMinutes": [minutes],
        "ProductsViewed": [products],
        "CartItems": [cart],
        "PreviousOrders": [orders],
        "DiscountUsed": [discount],
        "Membership": [membership]
    })

    prediction = model.predict(new_customer)

    if prediction[0] == "Yes":
        st.success("Customer is predicted to purchase!")
    else:
        st.info("Customer is predicted not to purchase.")