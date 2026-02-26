import streamlit as st
import pandas as pd
import joblib

# Load pipeline (preprocessing + model)
pipeline = joblib.load("best_model.pkl")

st.title("✈️ Flight Price Prediction App")
st.write("Enter flight details to predict the ticket price.")

# Collect categorical inputs
airline = st.selectbox("Airline", ["IndiGo", "Air India", "SpiceJet", "Jet Airways"])
source = st.selectbox("Source", ["Delhi", "Mumbai", "Bangalore", "Kolkata"])
destination = st.selectbox("Destination", ["Cochin", "Hyderabad", "Kolkata", "Delhi"])
additional_info = st.selectbox("Additional Info", ["No info", "In-flight meal not included", "Business class"])

# Collect route inputs (this is where your code snippet goes)
route_1 = st.selectbox("Route 1", ["Delhi", "Mumbai", "Bangalore", "Kolkata"])
route_2 = st.selectbox("Route 2", ["Cochin", "Hyderabad", "None"])
route_3 = st.selectbox("Route 3", ["None", "Delhi", "Mumbai"])
route_4 = st.selectbox("Route 4", ["None", "Delhi", "Mumbai"])
route_5 = st.selectbox("Route 5", ["None", "Delhi", "Mumbai"])

# Collect numeric inputs
total_stops = st.number_input("Total Stops", min_value=0, max_value=4, step=1)
day = st.number_input("Day of Journey", min_value=1, max_value=31, step=1)
month = st.number_input("Month of Journey", min_value=1, max_value=12, step=1)
dep_hour = st.number_input("Departure Hour", min_value=0, max_value=23, step=1)
dep_min = st.number_input("Departure Minute", min_value=0, max_value=59, step=1)
arrival_hour = st.number_input("Arrival Hour", min_value=0, max_value=23, step=1)
arrival_min = st.number_input("Arrival Minute", min_value=0, max_value=59, step=1)
duration_hours = st.number_input("Duration Hours", min_value=0, max_value=24, step=1)
duration_minutes = st.number_input("Duration Minutes", min_value=0, max_value=59, step=1)

if st.button("Predict Price"):
    # Build input_data with ALL features
    input_data = pd.DataFrame({
        'Airline': [airline],
        'Source': [source],
        'Destination': [destination],
        'Additional_Info': [additional_info],
        'Route_1': [route_1],
        'Route_2': [route_2],
        'Route_3': [route_3],
        'Route_4': [route_4],
        'Route_5': [route_5],
        'Total_Stops': [total_stops],
        'Day': [day],
        'Month': [month],
        'Dep_Hour': [dep_hour],
        'Dep_Min': [dep_min],
        'Arrival_Hour': [arrival_hour],
        'Arrival_Min': [arrival_min],
        'Duration_Hours': [duration_hours],
        'Duration_Minutes': [duration_minutes]
    })

    prediction = pipeline.predict(input_data)[0]
    st.success(f"Predicted Flight Price: ₹{prediction:.2f}")
