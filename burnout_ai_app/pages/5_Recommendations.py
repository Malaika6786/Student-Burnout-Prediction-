import streamlit as st
import warnings
import google.generativeai as genai

warnings.filterwarnings("ignore")

# -------------------- Gemini Configuration --------------------
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model_gemini = genai.GenerativeModel("gemini-2.5-flash")

# -------------------- Load CSS --------------------
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -------------------- Page Title --------------------
st.title("🗓 Personalized Burnout Recovery Plan")

# -------------------- Check Prediction --------------------
if "percentage" not in st.session_state:
    st.warning("Please generate prediction first.")
    st.stop()

# -------------------- Get Data --------------------
percentage = st.session_state["percentage"]
input_df = st.session_state["input_df"]

sleep = input_df["sleep_hours"].values[0]
study = input_df["study_hours"].values[0]
screen = input_df["screen_time_hours"].values[0]

# -------------------- Create Prompt --------------------
prompt = f"""
A university student has:
Burnout risk: {percentage:.2f}%
Sleep hours: {sleep}
Study hours: {study}
Screen time: {screen}

Generate a structured daily plan:
- Keep it concise (max 400 words)
- Use clear time blocks
- Include sleep, study, exercise, breaks
- If burnout > 60%, focus on recovery
- Do NOT repeat headings
- Do Not Bold anything
"""

# -------------------- Generate Plan --------------------
if "ai_plan" not in st.session_state:
    with st.spinner("Generating personalized plan..."):
        response = model_gemini.generate_content(prompt)
        st.session_state["ai_plan"] = response.text

# -------------------- Display Plan --------------------
st.subheader("💡 AI Personalized Daily Routine")

st.markdown(
    f"""
    <div class="card">
        <h3>Personalized Daily Recovery Plan</h3>
        <p>{st.session_state["ai_plan"].replace('\n', '<br>')}</p>
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------- Regenerate Button --------------------
if st.button("🔄 Regenerate Plan"):
    with st.spinner("Regenerating..."):
        response = model_gemini.generate_content(prompt)
        st.session_state["ai_plan"] = response.text
    st.rerun()