import joblib
import pandas as pd

model = joblib.load("house_price_model.pkl")

new_house = pd.DataFrame([{
    'area': 2500,
    'bedrooms': 4,
    'bathrooms': 3,
    'stories': 2,
    'parking': 2,
    'location_Delhi': 1,
    'location_Jaipur': 0,
    'location_Jodhpur': 0,
    'location_Mumbai': 0,
    'location_Pune': 0,
    'location_Hyderabad': 0
}])

prediction = model.predict(new_house)

print(f"Predicted Price: ₹ {prediction[0]:,.2f}")