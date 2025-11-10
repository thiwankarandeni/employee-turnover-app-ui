import streamlit as st
import requests

# ========== API ENDPOINT ==========
API_URL = "https://employeeturnoverpredictionapi.victorioussky-f4425e18.westus2.azurecontainerapps.io/predict"
# For local testing:
# API_URL = "http://localhost:8000/predict"

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="Employee Turnover Prediction",
    page_icon="💼",
    layout="centered",
)

hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Remove the white space where the header was */
    .block-container {
        padding-top: 1rem;
    }
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ========== HEADER ==========
st.markdown(
    """
    <h2 style='text-align: center; color:#16365D;'>Employee Turnover Prediction</h2>
    <p style='text-align: center; color: gray;'>Predict whether an employee is likely to stay or leave based on work-related factors.</p>
    <br>
    """,
    unsafe_allow_html=True
)

# ========== INPUT FORM ==========
with st.form("prediction_form"):
    st.subheader("Employee Information")

    col1, col2 = st.columns(2)

    with col1:
        satisfaction_level = st.slider("Satisfaction Level (0 - 1)", 0.0, 1.0, 0.5)
        performance = st.slider("Performance Score (0 - 1)", 0.0, 1.0, 0.7)
        number_projects = st.number_input("Number of Projects", min_value=1, max_value=20, value=3)
        monthly_hours = st.number_input("Monthly Working Hours", min_value=50, max_value=400, value=180)

    with col2:
        tenure = st.number_input("Years at Company", min_value=1, max_value=20, value=2)
        work_accident = st.selectbox("Work Accident (Yes/No)", ["No", "Yes"])
        promoted = st.selectbox("Promoted in Last 5 Years (Yes/No)", ["No", "Yes"])

        salary = st.selectbox("Salary Level", ["low", "medium", "high"])

        department = st.selectbox("Department", [
            "IT","RandD","accounting","hr","management","marketing",
            "product_mng","sales","support","technical"
        ])

    submitted = st.form_submit_button("Predict", use_container_width=True)

# ========== SEND REQUEST & DISPLAY RESULT ==========
if submitted:
    payload = {
        "satisfaction_level": satisfaction_level,
        "performance": performance,
        "number_projects": number_projects,
        "monthly_hours": monthly_hours,
        "tenure": tenure,
        "work_accident": 1 if work_accident == "Yes" else 0,
        "promoted": 1 if promoted == "Yes" else 0,
        "salary": salary,
        "department": department
    }

    try:
        response = requests.post(API_URL, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            prediction = result["prediction"]
            probability = result["probability"]

            if prediction == "Employee Will Leave":
                st.error(f"Prediction: {prediction} | Probability: {probability}")
            else:
                st.success(f"Prediction: {prediction} | Probability: {probability}")

        else:
            st.warning("Prediction failed. Please try again.")

    except Exception as e:
        st.error(f"Error connecting to API: {e}")
