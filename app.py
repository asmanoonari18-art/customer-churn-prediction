import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("model.pkl")

st.title("Customer Churn Prediction")

# ================= INPUTS =================

SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])

tenure = st.number_input("Tenure (Months)", min_value=0)

MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0)

TotalCharges = st.number_input("Total Charges", min_value=0.0)

gender_Male = st.selectbox("Gender Male", [0, 1])

Partner_Yes = st.selectbox("Partner", [0, 1])

Dependents_Yes = st.selectbox("Dependents", [0, 1])

PhoneService_Yes = st.selectbox("Phone Service", [0, 1])

MultipleLines_No_phone_service = st.selectbox(
    "Multiple Lines No Phone Service", [0, 1]
)

MultipleLines_Yes = st.selectbox("Multiple Lines Yes", [0, 1])

InternetService_Fiber_optic = st.selectbox(
    "Internet Service Fiber Optic", [0, 1]
)

InternetService_No = st.selectbox("Internet Service No", [0, 1])

OnlineSecurity_No_internet_service = st.selectbox(
    "Online Security No Internet Service", [0, 1]
)

OnlineSecurity_Yes = st.selectbox("Online Security Yes", [0, 1])

OnlineBackup_No_internet_service = st.selectbox(
    "Online Backup No Internet Service", [0, 1]
)

OnlineBackup_Yes = st.selectbox("Online Backup Yes", [0, 1])

DeviceProtection_No_internet_service = st.selectbox(
    "Device Protection No Internet Service", [0, 1]
)

DeviceProtection_Yes = st.selectbox("Device Protection Yes", [0, 1])

TechSupport_No_internet_service = st.selectbox(
    "Tech Support No Internet Service", [0, 1]
)

TechSupport_Yes = st.selectbox("Tech Support Yes", [0, 1])

StreamingTV_No_internet_service = st.selectbox(
    "Streaming TV No Internet Service", [0, 1]
)

StreamingTV_Yes = st.selectbox("Streaming TV Yes", [0, 1])

StreamingMovies_No_internet_service = st.selectbox(
    "Streaming Movies No Internet Service", [0, 1]
)

StreamingMovies_Yes = st.selectbox("Streaming Movies Yes", [0, 1])

Contract_One_year = st.selectbox("Contract One Year", [0, 1])

Contract_Two_year = st.selectbox("Contract Two Year", [0, 1])

PaperlessBilling_Yes = st.selectbox("Paperless Billing", [0, 1])

PaymentMethod_Credit_card_automatic = st.selectbox(
    "Payment Method Credit Card Automatic", [0, 1]
)

PaymentMethod_Electronic_check = st.selectbox(
    "Payment Method Electronic Check", [0, 1]
)

PaymentMethod_Mailed_check = st.selectbox(
    "Payment Method Mailed Check", [0, 1]
)

# ================= PREDICTION =================

if st.button("Predict"):

    data = np.array([[
        SeniorCitizen,
        tenure,
        MonthlyCharges,
        TotalCharges,
        gender_Male,
        Partner_Yes,
        Dependents_Yes,
        PhoneService_Yes,
        MultipleLines_No_phone_service,
        MultipleLines_Yes,
        InternetService_Fiber_optic,
        InternetService_No,
        OnlineSecurity_No_internet_service,
        OnlineSecurity_Yes,
        OnlineBackup_No_internet_service,
        OnlineBackup_Yes,
        DeviceProtection_No_internet_service,
        DeviceProtection_Yes,
        TechSupport_No_internet_service,
        TechSupport_Yes,
        StreamingTV_No_internet_service,
        StreamingTV_Yes,
        StreamingMovies_No_internet_service,
        StreamingMovies_Yes,
        Contract_One_year,
        Contract_Two_year,
        PaperlessBilling_Yes,
        PaymentMethod_Credit_card_automatic,
        PaymentMethod_Electronic_check,
        PaymentMethod_Mailed_check
    ]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Customer is likely to Churn ❌")
    else:
        st.success("Customer is likely to Stay ✅")