import streamlit as st
import pandas as pd
import joblib
import os

# Load trained model
model = joblib.load("placement_model.pkl")

# Education Cover Page Design
st.set_page_config(
    page_title="Student Placement Prediction AI",
    page_icon="🎓",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e3f2fd, #ffffff);
}
.hero {
    background: linear-gradient(120deg, #123b70, #2879b9);
    padding: 35px;
    border-radius: 20px;
    text-align: center;
    color: white;
}
.cap {
    font-size: 75px;
}
.hero h1 {
    color: white;
    font-size: 32px;
}
.hero p {
    color: white;
    font-size: 17px;
}
</style>

<div class="hero">
    <div class="cap">🎓</div>
    <h1>Student Placement Prediction AI</h1>
    <p>Empowering Students Through Education and Artificial Intelligence</p>
    <p>Predict Your Career Opportunities</p>
</div>
""", unsafe_allow_html=True)

st.write("")


st.title("🎓 Student Placement Prediction")
st.write("Enter student details to predict placement.")

# Student inputs
age = st.number_input("Age", min_value=15, max_value=60, value=21)
cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.0)
branch = st.text_input("Branch", "Computer Science")
degree = st.text_input("Degree", "B.Tech")
aptitude = st.number_input("Aptitude Test Score", min_value=0.0, max_value=100.0, value=70.0)
certifications = st.number_input("Certifications", min_value=0, value=1)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
backlogs = st.number_input("Backlogs", min_value=0, value=0)
soft_skills = st.number_input("Soft Skills Rating", min_value=0.0, max_value=10.0, value=7.0)
internships = st.number_input("Internships", min_value=0, value=1)
projects = st.number_input("Projects", min_value=0, value=2)
communication = st.number_input("Communication Skills", min_value=0.0, max_value=100.0, value=70.0)
coding = st.number_input("Coding Skills", min_value=0.0, max_value=100.0, value=70.0)

if st.button("Predict Placement"):

    input_data = pd.DataFrame([{
        "Age": age,
        "Branch": branch,
        "Degree": degree,
        "CGPA": cgpa,
        "Aptitude_Test_Score": aptitude,
        "Certifications": certifications,
        "Gender": gender,
        "Backlogs": backlogs,
        "Soft_Skills_Rating": soft_skills,
        "Internships": internships,
        "Projects": projects,
        "Communication_Skills": communication,
        "Coding_Skills": coding
    }])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    st.write(prediction[0])
