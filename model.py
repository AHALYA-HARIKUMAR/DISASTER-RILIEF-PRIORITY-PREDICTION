import streamlit as st
import pandas as pd
import joblib


model = joblib.load("disaster_model.pkl")
X_columns = joblib.load("X_columns.pkl")


st.title("🌍 Disaster Relief Priority Prediction System")
st.write("Enter disaster details to estimate rescue priority.")


population_affected = st.number_input("Population Affected", min_value=0)

houses_damaged = st.number_input("Houses Damaged", min_value=0)

hospitals_damaged = st.number_input("Hospitals Damaged", min_value=0)

road_damage_km = st.number_input("Road Damage (km)", min_value=0.0)

severity_index = st.slider("Severity Index", 0.0, 10.0)

distance_from_warehouse = st.number_input("Distance From Warehouse (km)", min_value=0.0)

response_delay_hours = st.number_input("Response Delay (hours)", min_value=0.0)

previous_disasters = st.number_input("Previous Disasters", min_value=0)

disaster_type = st.selectbox(
    "Disaster Type",
    ["Flood", "Cyclone", "Earthquake", "Landslide"]
)

weather_condition = st.selectbox(
    "Weather Condition",
    ["Clear", "Rain", "Storm"]
)


if st.button("Predict Priority"):

    # Create dataframe
    input_data = pd.DataFrame({
        "population_affected":[population_affected],
        "houses_damaged":[houses_damaged],
        "hospitals_damaged":[hospitals_damaged],
        "road_damage_km":[road_damage_km],
        "severity_index":[severity_index],
        "distance_from_warehouse":[distance_from_warehouse],
        "response_delay_hours":[response_delay_hours],
        "previous_disasters":[previous_disasters],
        "disaster_type":[disaster_type],
        "weather_condition":[weather_condition]
    })

    
    input_encoded = pd.get_dummies(
        input_data,
        columns=["disaster_type","weather_condition"],
        drop_first=True
    )

    
    input_encoded = input_encoded.reindex(columns=X_columns, fill_value=0)

    
    prediction = model.predict(input_encoded)

    priority = prediction[0]

    
    st.subheader(f"Predicted Priority Level: {priority}")

    if priority == 2:
        st.error("🚨 High Priority - Immediate Rescue Required")

    elif priority == 1:
        st.warning("⚠️ Medium Priority - Rescue Needed Soon")

    elif priority == 0:
        st.success("✅ Low Priority - Situation Under Control")