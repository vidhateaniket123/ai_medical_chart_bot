import matplotlib.pyplot as plt
import streamlit as st

def show_dashboard():
    st.subheader("📊 Health Dashboard")

    # Dummy health data
    days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    sugar = [120, 130, 110, 140, 125, 118, 135]
    bp = [120, 125, 119, 130, 128, 122, 124]

    fig, ax = plt.subplots()
    ax.plot(days, sugar, label="Sugar Level", marker="o")
    ax.plot(days, bp, label="Blood Pressure", marker="s")
    ax.legend()
    st.pyplot(fig)
