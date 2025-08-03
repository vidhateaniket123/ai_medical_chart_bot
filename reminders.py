import streamlit as st

reminders = []

def add_reminder(medicine, time):
    reminders.append({"medicine": medicine, "time": time})

def show_reminders():
    st.subheader("⏰ Medicine Reminders")
    for r in reminders:
        st.info(f"Take {r['medicine']} at {r['time']}")
