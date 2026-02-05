import streamlit as st
import requests
import json

# Title and Description
st.title("Customer Churn Prediction")
st.write("""
This app allows you to input customer details and get predictions about churn using a deployed FastAPI model.
""")

# Input Form
with st.form("prediction_form"):
    MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0, max_value=1000.0, step=0.1)
    tenure = st.number_input("Tenure (Months)", min_value=0, max_value=100, step=1)
    TotalCharges = st.number_input("Total Charges", min_value=0.0, max_value=10000.0, step=0.1)
    Contract = st.selectbox("Contract", ["month-to-month", "one year", "two year"])
    OnlineSecurity = st.selectbox("Online Security", ["yes", "no"])
    PaymentMethod = st.selectbox("Payment Method", ["electronic check", "credit card (automatic)", "bank transfer (automatic)", "mailed check"])
    TechSupport = st.selectbox("Tech Support", ["yes", "no"])
    InternetService = st.selectbox("Internet Service", ["DSL", "fiber optic", "no"])
    gender = st.selectbox("Gender", ["male", "female"])
    OnlineBackup = st.selectbox("Online Backup", ["yes", "no"])
    PaperlessBilling = st.selectbox("Paperless Billing", ["yes", "no"])
    SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
    DeviceProtection = st.selectbox("Device Protection", ["yes", "no"])
    MonthlyCharges_Binned = st.selectbox("Monthly Charges Binned", ["Low", "Medium", "High"])
    StreamingMovies = st.selectbox("Streaming Movies", ["yes", "no"])
    StreamingTV = st.selectbox("Streaming TV", ["yes", "no"])
    Dependents = st.selectbox("Dependents", ["yes", "no"])
    MultipleLines = st.selectbox("Multiple Lines", ["yes", "no"])
    PhoneService = st.selectbox("Phone Service", ["yes", "no"])
    Partner = st.selectbox("Partner", ["yes", "no"])

    # Submit Button
    submitted = st.form_submit_button("Predict")

# Make Prediction
if submitted:
    # Prepare the input payload
    input_data = {
        "MonthlyCharges": MonthlyCharges,
        "tenure": tenure,
        "TotalCharges": TotalCharges,
        "Contract": Contract,
        "OnlineSecurity": OnlineSecurity,
        "PaymentMethod": PaymentMethod,
        "TechSupport": TechSupport,
        "InternetService": InternetService,
        "gender": gender,
        "OnlineBackup": OnlineBackup,
        "PaperlessBilling": PaperlessBilling,
        "SeniorCitizen": SeniorCitizen,
        "DeviceProtection": DeviceProtection,
        "MonthlyCharges_Binned": MonthlyCharges_Binned,
        "StreamingMovies": StreamingMovies,
        "StreamingTV": StreamingTV,
        "Dependents": Dependents,
        "MultipleLines": MultipleLines,
        "PhoneService": PhoneService,
        "Partner": Partner
    }

    # FastAPI endpoint
    api_url = "http://127.0.0.1:8000/predict/"  # Update this to your deployed API URL

    try:
        # Send request to the API
        response = requests.post(api_url, json=input_data)
        result = response.json()

        if "error" in result:
            st.error(f"Error: {result['error']}")
        else:
            st.success(f"Prediction: {result['prediction']}")
    except Exception as e:
        st.error(f"Failed to connect to the API. Error: {str(e)}")
