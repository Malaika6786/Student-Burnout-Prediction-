import streamlit as st
import pickle
import warnings
import logging

# Clean warnings for professional UI
warnings.filterwarnings("ignore")
logging.getLogger("xgboost").setLevel(logging.ERROR)

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📊 Burnout Prediction Result")

# Check if user has entered input
if "input_df" not in st.session_state:
    st.warning("Please enter data on Input page first.")

else:
    # Load saved model dictionary
    with open("model/burnout_model.pkl", "rb") as f:
        model_data = pickle.load(f)

    # Extract components
    model = model_data["model"]
    y_min = model_data["y_min"]
    y_max = model_data["y_max"]

    # Make prediction
    prediction = model.predict(st.session_state["input_df"])[0]

    # Convert to percentage (Min-Max scaling)
    percentage = (prediction - y_min) / (y_max - y_min) * 100

    # Clamp percentage between 0 and 100 (prevents progress bar error)
    percentage = max(0, min(100, percentage))

    # Save values to session
    st.session_state["prediction"] = prediction
    st.session_state["percentage"] = percentage

    # Display percentage
    st.metric("Burnout Risk Percentage", f"{percentage:.2f}%")

    # Progress bar
    st.progress(int(percentage))

    # Risk classification
    if percentage < 20:
        st.success("Low Burnout Risk")
    elif percentage < 50:
        st.warning("Moderate Burnout Risk")
    else:
        st.error("High Burnout Risk")

    # Optional Debug (remove later)
    # st.write("Raw Prediction:", prediction)
    # st.write("Min:", y_min, "Max:", y_max)
    st.write("Burnout Score:", percentage)