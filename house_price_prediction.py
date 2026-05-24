# # Import libraries
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error, r2_score

# # Load dataset
# data = pd.read_csv("housing.csv")

# print("Original Dataset:")
# print(data.head())

# # Convert location text into numbers
# # One Hot Encoding
# data = pd.get_dummies(data, columns=['location'], drop_first=True)

# print("\nDataset After Encoding:")
# print(data.head())

# # Features and Target
# X = data.drop('price', axis=1)
# y = data['price']

# # Train-test split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Create model
# model = LinearRegression()

# # Train model
# model.fit(X_train, y_train)

# # Predictions
# y_pred = model.predict(X_test)

# # Evaluation
# print("\nModel Performance:")
# print("MAE:", mean_absolute_error(y_test, y_pred))
# print("R2 Score:", r2_score(y_test, y_pred))

# # Predict New House
# # Example:
# # area=2500
# # bedrooms=4
# # bathrooms=3
# # stories=2
# # parking=2
# # location_Bangalore=0
# # location_Delhi=1
# # location_Jaipur=0
# # location_Mumbai=0

# new_house = np.array([[
#     2500,  # area
#     4,     # bedrooms
#     3,     # bathrooms
#     2,     # stories
#     2,     # parking

#     # Location columns
#     0,  # location_Bangalore
#     1,  # location_Delhi
#     0,  # location_Hyderabad
#     0,  # location_Jaipur
#     0,  # location_Jodhpur
#     0,  # location_Mumbai
#     0   # location_Pune
# ]])

# predicted_price = model.predict(new_house)

# print("\nPredicted House Price:")
# print(f"₹ {predicted_price[0]:,.2f}")

# # Visualization
# plt.scatter(y_test, y_pred)

# plt.xlabel("Actual Price")
# plt.ylabel("Predicted Price")
# plt.title("Actual vs Predicted House Prices")

# plt.show()


# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("housing.csv")

print("First 5 Rows:")
print(data.head())

# One Hot Encoding for location
data = pd.get_dummies(data, columns=['location'], drop_first=True)

print("\nColumns After Encoding:")
print(data.columns)

# Features and target
X = data.drop('price', axis=1)
y = data['price']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predictions on test data
y_pred = model.predict(X_test)

# Evaluation
print("\nModel Performance")
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# =========================
# USER INPUT SECTION
# =========================

print("\nEnter House Details")

area = int(input("Enter area in sq ft : "))
bedrooms = int(input("Enter bedrooms: "))
bathrooms = int(input("Enter bathrooms: "))
stories = int(input("Enter stories: "))
parking = int(input("Enter parking spaces: "))
location = input("Enter location: ")

# Create input dataframe with all columns
new_house = pd.DataFrame(columns=X.columns)

# Add values
new_house.loc[0] = 0

new_house['area'] = area
new_house['bedrooms'] = bedrooms
new_house['bathrooms'] = bathrooms
new_house['stories'] = stories
new_house['parking'] = parking

# Set selected location column to 1
location_column = 'location_' + location

if location_column in new_house.columns:
    new_house[location_column] = 1
else:
    print("\nLocation not found in dataset!")
    exit()

# Predict price
predicted_price = model.predict(new_house)

print("\nPredicted House Price:")
print(f"₹ {predicted_price[0]:,.2f}")

# =========================
# VISUALIZATION
# =========================

plt.scatter(y_test, y_pred)

plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted House Prices")

plt.show()