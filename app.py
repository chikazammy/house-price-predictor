import streamlit as st
import pandas as pd 
import numpy as np
from sklearn.linear_model import LinearRegression

st.title("House Price Prediction - Chika Project")

st.write("Enter house details to predict price")

bedrooms = st.slider("Bedrooms", 1, 10, 3)
bathrooms = st.slider("Bathrooms", 1, 5, 2)
sqft = st.number_input("Square Feet", 500, 10000, 1500)
location = st.selectbox("Location", ["Port Harcourt", "Lagos", "Abuja", "Enugu"])


data = {
    'bedrooms': [2, 3, 4, 3, 5, 2, 4, 3],
    'bathrooms': [1, 2, 3, 2, 3, 1, 2, 2],
    'sqft': [1000, 1500, 2000, 1400, 3000, 900, 2200, 1600],
    'price': [15000000, 25000000, 40000000, 23000000, 65000000, 12000000, 45000000, 27000000]
}
df = pd.DataFrame(data)

X = df[['bedrooms', 'bathrooms', 'sqft']]
y = df['price']

model = LinearRegression()
model.fit(X, y)

if st.button("Predict Price"):
    prediction = model.predict([[bedrooms, bathrooms, sqft]])
    st.success(f"Predicted Price for{location}: {prediction[0]:,.2f}")