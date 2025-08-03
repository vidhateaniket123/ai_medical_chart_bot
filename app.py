import streamlit as st
import os
from chatbot import chat_with_ai
from remedies import get_remedy
from medicines import get_medicine
from exercises import get_exercise
from nutrition import get_nutrition
from symptom_checker import predict_disease
from lab_report_analyzer import analyze_lab_report
from reminders import add_reminder, show_reminders
from dashboard import show_dashboard
from emergency import emergency_call
from database import init_db, save_data

# Initialize database
init_db()

st.set_page_config(page_title="AI Medical Chart Bot", layout="wide")
st.title("🏥 AI Medical Chart Bot")

# --- Problem Input ---
problem = st.text_input("Enter your problem (e.g., fever, cough, acidity)")

if st.button("Get Suggestions"):
    if problem:
        st.subheader("💊 Medicine")
        st.write(get_medicine(problem))

        st.subheader("🏋️ Exercise")
        st.write(get_exercise(problem))

        st.subheader("🌿 Home Remedies")
        st.write(get_remedy(problem))

        st.subheader("🥗 Nutrition / Diet")
        st.write(get_nutrition(problem))

        st.subheader("🤖 AI Chatbot Advice")
        st.write(chat_with_ai(f"I have {problem}, suggest remedies."))

# --- Symptom Checker ---
st.subheader("🔍 Symptom Checker")
fever = st.checkbox("Fever")
cough = st.checkbox("Cough")
acidity = st.checkbox("Acidity")

if st.button("Check Possible Disease"):
    symptoms = {"fever": int(fever), "cough": int(cough), "acidity": int(acidity)}
    result = predict_disease(symptoms)
    st.success(f"Possible condition: {result}")

# --- Lab Report Analyzer ---
st.subheader("📄 Upload Lab Report")
uploaded_file = st.file_uploader("Upload report (jpg/png)", type=["jpg", "png", "jpeg"])
if uploaded_file:
    file_path = os.path.join("data", uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    text, analysis = analyze_lab_report(file_path)
    st.text_area("Extracted Text", text, height=200)
    st.write("🧪 Analysis:")
    for res in analysis:
        st.success(res)

# --- Reminders ---
st.subheader("💊 Medicine Reminders")
med = st.text_input("Medicine Name")
time = st.time_input("Reminder Time")
if st.button("Add Reminder"):
    add_reminder(med, time.strftime("%H:%M"))
    st.success("Reminder Added!")
show_reminders()

# --- Dashboard ---
if st.checkbox("📊 Show Health Dashboard"):
    show_dashboard()

# --- Emergency ---
if st.button("🚨 Emergency SOS"):
    st.error("Opening nearest hospitals in Google Maps...")
    emergency_call()
