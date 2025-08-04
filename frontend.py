import streamlit as st
import requests

API_URL = "http://13.60.85.9:8000/predict"

st.title("Insurance Premium Category Predictor")
st.markdown("Enter your details below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox("Are you a smoker?", options=[True, False])
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox(
    "Occupation",
    ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
)

if st.button("Predict Premium Category"):
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(API_URL, json=input_data)
        result = response.json()

        if response.status_code == 200:
            # Show prediction if available
            if "response" in result:
                prediction = result["response"]
                st.success(f"Predicted Insurance Premium Category: **{prediction['predicted_category']}**")
                st.write("🔍 Confidence:", prediction.get("confidence", "N/A"))
                st.write("📊 Class Probabilities:")
                st.json(prediction.get("class_probabilities", {}))
            else:
                st.success("Prediction received:")
                st.write(result)
        elif response.status_code == 422:
            # Validation error from backend (e.g., negative age)
            error_detail = result.get("detail", [])
            for err in error_detail:
                if "age" in str(err):
                    st.error("❌ Age cannot be negative. Please enter a valid age.")
                    break
            else:
                st.error("❌ Invalid input. Please check your details.")
            st.write(result)
        else:
            st.error(f"API Error: {response.status_code}")
            st.write(result)

    except requests.exceptions.ConnectionError:
        st.error("❌ Could not connect to the FastAPI server. Make sure it's running.")