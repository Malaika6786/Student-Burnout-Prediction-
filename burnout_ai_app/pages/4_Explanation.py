import streamlit as st
import pickle
import shap
import matplotlib.pyplot as plt
import warnings
import google.generativeai as genai
import streamlit as st

# Configure Gemini
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

model_gemini = genai.GenerativeModel("gemini-2.5-flash")

warnings.filterwarnings("ignore")

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("🔍 Burnout Score Explanation")

if "input_df" not in st.session_state:
    st.warning("Please complete Input and Output pages first.")

else:
    # Load model
    with open("model/burnout_model.pkl", "rb") as f:
        model_data = pickle.load(f)

    model = model_data["model"]

    # ✅ DEFINE input_df HERE
    input_df = st.session_state["input_df"]

    # Ensure correct feature order
    input_df = input_df[model_data["features"]]

    # SHAP Explainer
    explainer = shap.Explainer(model)
    shap_values = explainer(input_df)

    st.subheader("Feature Impact on Burnout Score")

    # Plot
    fig, ax = plt.subplots()
    shap.plots.waterfall(shap_values[0], show=False)
    st.pyplot(fig)
    plt.close(fig)

    # Detailed explanation
    st.subheader("Top Contributing Factors")

    import numpy as np

    values = np.abs(shap_values.values[0])
    feature_names = input_df.columns
    sorted_idx = np.argsort(values)[::-1]

    for i in sorted_idx[:5]:
        st.write(f"• {feature_names[i]} significantly influenced your burnout level.")

import numpy as np

values = np.abs(shap_values.values[0])
feature_names = input_df.columns
sorted_idx = np.argsort(values)[::-1]

top_features = [feature_names[i] for i in sorted_idx[:3]]
percentage = st.session_state["percentage"]

prompt = f"""
A student has a burnout risk score of {percentage:.2f}%.

Top contributing factors:
{top_features}

Explain in simple, professional language:
- Why these factors increase or decrease burnout
- What this means for the student
- Keep tone supportive, not alarming
- 150–200 words
"""
with st.spinner("✨ AI is generating your personalized analysis..."):
    response = model_gemini.generate_content(prompt)

st.subheader("AI-Based Detailed Explanation")
st.markdown(
    f"""
    <div class="card">
        <h3>AI Psychological Insight</h3>
        <p>{response.text}</p>
    </div>
    """,
    unsafe_allow_html=True
)

response = model_gemini.generate_content(prompt)

st.markdown(
    f"""
    <div class="card">
        <h3>AI Psychological Insight</h3>
        <p>{response.text}</p>
    </div>
    """,
    unsafe_allow_html=True
)