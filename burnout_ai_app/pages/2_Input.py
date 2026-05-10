import streamlit as st
import pandas as pd
import pickle
import warnings
warnings.filterwarnings("ignore")

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📋 Enter Student Details")

with open("model/features.pkl", "rb") as f:
    features = pickle.load(f)

# Layout
col1, col2 = st.columns(2)

# Layout
col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 30, 22)
    study_hours = st.slider("Study Hours", 0.0, 12.0, 8.0)
    self_study_hours = st.slider("Self Study Hours", 0.0, 10.0, 6.0)
    online_classes_hours = st.slider("Online Classes Hours", 0.0, 8.0, 4.0)
    social_media_hours = st.slider("Social Media Hours", 0.0, 10.0, 6.0)
    gaming_hours = st.slider("Gaming Hours", 0.0, 8.0, 5.0)
    sleep_hours = st.slider("Sleep Hours", 0.0, 10.0, 1.0)

with col2:
    screen_time_hours = st.slider("Screen Time Hours", 0.0, 15.0, 12.0)
    exercise_minutes = st.slider("Exercise Minutes", 0, 120, 0)
    caffeine_intake_mg = st.slider("Caffeine Intake (mg)", 0, 600, 450)
    productivity_score = st.slider("Productivity Score", 0, 100, 10)
    exam_score = st.slider("Exam Score", 0, 100, 30)
    mental_health_score = st.slider("Mental Health Score", 0, 100, 20)
    focus_index = st.slider("Focus Index", 0, 100, 25)

# Selectboxes with correct default index
gender = st.selectbox("Gender", ["Female", "Male", "Other"], index=1)
academic_level = st.selectbox("Academic Level", ["Undergraduate", "Postgraduate"], index=0)
part_time_job = st.selectbox("Part Time Job", ["No", "Yes"], index=1)
upcoming_deadline = st.selectbox("Upcoming Deadline", ["No", "Yes"], index=1)
internet_quality = st.selectbox("Internet Quality", ["Good", "Poor"], index=1)

if st.button("🚀 Save Inputs"):

    input_data = {col: 0 for col in features}

    input_data.update({
        "age": age,
        "study_hours": study_hours,
        "self_study_hours": self_study_hours,
        "online_classes_hours": online_classes_hours,
        "social_media_hours": social_media_hours,
        "gaming_hours": gaming_hours,
        "sleep_hours": sleep_hours,
        "screen_time_hours": screen_time_hours,
        "exercise_minutes": exercise_minutes,
        "caffeine_intake_mg": caffeine_intake_mg,
        "productivity_score": productivity_score,
        "exam_score": exam_score,
        "gender_Male": 1 if gender == "Male" else 0,
        "gender_Other": 1 if gender == "Other" else 0,
        "academic_level_Undergraduate": 1 if academic_level == "Undergraduate" else 0,
        "academic_level_Postgraduate": 1 if academic_level == "Postgraduate" else 0,
        "part_time_job_1": 1 if part_time_job == "Yes" else 0,
        "upcoming_deadline_1": 1 if upcoming_deadline == "Yes" else 0,
        "internet_quality_Good": 1 if internet_quality == "Good" else 0,
        "internet_quality_Poor": 1 if internet_quality == "Poor" else 0,
    })

    st.session_state["input_df"] = pd.DataFrame([input_data]).astype(float)
    st.success("Inputs Saved Successfully! Now go to Output Page.")