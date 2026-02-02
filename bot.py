import streamlit as st
import pandas as pd
import time
from datetime import datetime

# --- PAGE CONFIG ---
st.set_page_config(page_title="JEE-Flow Focus Engine", layout="wide")

# --- CUSTOM CSS FOR UI ---
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #FF4B4B; color: white; }
    .main { background-color: #f0f2f6; }
    .stMetric { background-color: white; padding: 15px; border-radius: 15px; box-shadow: 2px 2px 10px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (Daily Stats) ---
st.sidebar.title("🎯 Your Progress")
today = datetime.now().strftime("%d %B, %Y")
st.sidebar.write(f"Today: **{today}**")

# Subject Goal Tracker
st.sidebar.subheader("Daily Goals")
p_goal = st.sidebar.slider("Physics (hrs)", 0, 8, 2)
c_goal = st.sidebar.slider("Chemistry (hrs)", 0, 8, 2)
m_goal = st.sidebar.slider("Maths (hrs)", 0, 8, 2)

# --- MAIN APP INTERFACE ---
st.title("🚀 JEE-Flow: Focus & Habit Tracker")

tab1, tab2, tab3, tab4 = st.tabs(["⏱️ Pomodoro Timer", "📊 Study Analytics", "📋 Daily Checklist", "🏆 Rank Predictor"])

# --- 1. POMODORO TIMER (The Main Feature) ---
with tab1:
    st.header("Deep Work Timer")
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.write("Stay focused for 25 minutes, then take a 5 min break.")
        t_choice = st.selectbox("Select Session", ["Study (25m)", "Short Break (5m)", "Long Break (15m)"])
        
        duration = 25 * 60 if "Study" in t_choice else (5 * 60 if "Short" in t_choice else 15 * 60)
        
        if st.button("🔥 Start Focus Session"):
            t_placeholder = st.empty()
            p_bar = st.progress(0)
            for t in range(duration, 0, -1):
                mins, secs = divmod(t, 60)
                t_placeholder.markdown(f"<h1 style='text-align: center; font-size: 100px;'>{mins:02d}:{secs:02d}</h1>", unsafe_allow_html=True)
                p_bar.progress((duration - t) / duration)
                time.sleep(1)
            st.success("Session Complete! 🎉")
            st.balloons()

# --- 2. STUDY ANALYTICS (Data Visualization) ---
with tab2:
    st.header("Weekly Study Distribution")
    # Dummy data for chart (Bina API)
    study_data = pd.DataFrame({
        'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
        'Physics': [2, 3, 4, 2, 5, 3, 6],
        'Chemistry': [3, 2, 1, 4, 2, 5, 4],
        'Maths': [4, 4, 3, 2, 3, 4, 5]
    })
    st.bar_chart(study_data.set_index('Day'))
    st.info("💡 Tip: You spend more time on Maths. Focus more on Chemistry revision!")

# --- 3. DAILY CHECKLIST ---
with tab3:
    st.header("JEE Daily Targets")
    tasks = ["Solve 20 PYQs", "Revise Inorganic Notes", "Give Mock Test", "Analyze Weak Topics"]
    for task in tasks:
        st.checkbox(task)
    
    new_task = st.text_input("Add Custom Task")
    if st.button("Add"):
        st.write(f"Added: {new_task}")

# --- 4. RANK PREDICTOR (Static Data based) ---
with tab4:
    st.header("JEE Main Rank Predictor (2025-26)")
    score = st.number_input("Enter your Expected Score (0-300)", 0, 300, 150)
    
    # Static logic based on previous years' trends
    if score > 280: rank = "1 - 500"
    elif score > 250: rank = "500 - 2,000"
    elif score > 200: rank = "2,000 - 10,000"
    elif score > 150: rank = "10,000 - 35,000"
    else: rank = "Below 50,000"
    
    st.metric("Predicted Rank Range", rank)
    st.warning("Note: This is based on previous years' data. Actual rank may vary.")

# --- AD SPACE (For Monetization) ---
st.write("---")
st.markdown("<div style='text-align: center; color: grey;'>Special Offer: Get Best Books for JEE at 20% Off! (Your Ad Link Here)</div>", unsafe_allow_html=True)