import streamlit as st
import warnings
import logging

warnings.filterwarnings("ignore")
logging.getLogger("xgboost").setLevel(logging.ERROR)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Burnout Analysis System",
    page_icon="🧠",
    layout="wide"
)

# ---------------- LOAD CSS ----------------
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- PAGE TITLE ----------------
st.title(" AI-Powered Student Burnout Analysis Platform")

# ---------------- LAYOUT ----------------
col1, col2 = st.columns([2, 1])

# ---------------- LEFT SIDE CONTENT ----------------
with col1:
    st.markdown("""
    <div class="content-box">

    <h2> AI-Based Student Burnout Prediction & Recovery System</h2>

    <h3> Project Overview</h3>

    This AI-powered web application predicts burnout risk among university students 
    and provides personalized recovery recommendations using Machine Learning 
    and Generative AI technologies.

    <h3> Key Features</h3>

    • Burnout Risk Prediction using trained ML model  
    • Interactive input dashboard  
    • Real-time risk percentage calculation  
    • AI-generated personalized daily recovery plan  
    • Lifestyle improvement suggestions  
    • Structured 24-hour routine creation  
    • Smart recommendations based on risk level  

    <h3> Technologies Used</h3>

    • Streamlit (Frontend Web Interface)  
    • Scikit-Learn (Machine Learning Model)  
    • Google Gemini API (Generative AI Recommendations)  
    • Python  

    <h3> Project Objective</h3>

    To help students maintain mental well-being, improve productivity, 
    and prevent academic burnout through data-driven insights and AI guidance.

    </div>
    """, unsafe_allow_html=True)

# ---------------- RIGHT SIDE IMAGE ----------------
with col2:
    st.image(
        "https://i.pinimg.com/736x/a5/fc/53/a5fc5329c9f5bfd2b09bd2cfee9ce778.jpg",
        use_container_width=True
    )