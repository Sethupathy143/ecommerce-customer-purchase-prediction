import pandas as pd
import joblib

# Load the trained model
model = joblib.load("best_purchase_model.pkl")

# Create new customer data
new_customer = pd.DataFrame({
    'Age': [25],
    'Gender': ['Male'],
    'DeviceType': ['Mobile'],
    'TrafficSource': ['Google'],
    'PagesViewed': [10],
    'BrowsingMinutes': [15],
    'ProductsViewed': [5],
    'CartItems': [2],
    'PreviousOrders': [3],
    'DiscountUsed': ['Yes'],
    'Membership': ['Gold']
})

# Predict purchase
prediction = model.predict(new_customer)

print("Customer Purchase Prediction:", prediction[0])