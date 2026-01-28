import streamlit as st
import pandas as pd
import joblib

# Load trained model and feature columns
model = joblib.load("model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.set_page_config(page_title="Real Estate Price Prediction")
st.title("🏠 Real Estate Price Prediction")

st.write("Enter property details to predict the price")

# User inputs (numeric)
total_sqft = st.number_input("Total Square Feet", min_value=300)
bath = st.number_input("Bathrooms", min_value=1)
balcony = st.number_input("Balconies", min_value=0)
bhk = st.number_input("BHK", min_value=1)

# User inputs (categorical)
location = st.text_input("Location")
area_type = st.selectbox(
    "Area Type",
    ["Built-up Area", "Super built-up Area", "Plot Area"]
)
availability = st.selectbox(
    "Availability",
    ["Ready To Move", "Immediate Possession", "Under Construction"]
)

if st.button("Predict Price"):
    # Create empty input dataframe with same columns as training
    input_df = pd.DataFrame(0, index=[0], columns=model_columns)

    # Fill numeric features
    input_df["total_sqft"] = total_sqft
    input_df["bath"] = bath
    input_df["balcony"] = balcony
    input_df["bhk"] = bhk

    # Handle location
    location_col = f"location_{location}"
    if location_col in input_df.columns:
        input_df[location_col] = 1
    else:
        input_df["location_other"] = 1

    # Handle area type
    area_col = f"area_type_{area_type}"
    if area_col in input_df.columns:
        input_df[area_col] = 1

    # Handle availability
    avail_col = f"availability_{availability}"
    if avail_col in input_df.columns:
        input_df[avail_col] = 1

    # Predict
    prediction = model.predict(input_df)[0]

    st.success(f"Estimated Price: ₹ {prediction:.2f} Lakhs")

