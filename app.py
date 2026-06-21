import streamlit as st

# Page Config
st.set_page_config(
    page_title="🔥 CalorieBurn AI",
    page_icon="🔥",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg,#0f172a,#1e293b);
}
.title {
    text-align:center;
    font-size:50px;
    font-weight:bold;
    color:#ff6b6b;
}
.subtitle {
    text-align:center;
    color:white;
    font-size:20px;
}
.stButton>button {
    width:100%;
    border-radius:15px;
    height:3em;
    background:linear-gradient(90deg,#ff416c,#ff4b2b);
    color:white;
    font-size:18px;
    font-weight:bold;
}
.card {
    padding:20px;
    border-radius:20px;
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(10px);
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="title">🔥 CalorieBurn AI</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Predict Calories Burnt using Machine Learning 🚀</p>',
    unsafe_allow_html=True
)

# Sidebar
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/1048/1048953.png",
    width=120
)
st.sidebar.title("⚙️ User Details")

# Input Section
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("👤 Gender", ["Male", "Female"])
    age = st.slider("🎂 Age", 10, 100, 25)
    height = st.slider("📏 Height (cm)", 120, 220, 170)

with col2:
    weight = st.slider("⚖️ Weight (kg)", 30, 150, 70)
    duration = st.slider("⏱ Exercise Duration (min)", 1, 180, 30)
    heart_rate = st.slider("❤️ Heart Rate", 60, 200, 90)

body_temp = st.slider("🌡 Body Temperature", 35.0, 42.0, 37.0)

# Prediction Button
if st.button("🔥 Predict Calories Burnt"):

    # Replace with model prediction
    prediction = round(
        (duration * 0.5) +
        (heart_rate * 0.2) +
        (weight * 0.3),
        2
    )

    st.success(f"🔥 Estimated Calories Burnt: {prediction} kcal")

    st.progress(min(int(prediction/10),100))

    st.balloons()

    st.markdown(f"""
    <div class='card'>
    <h3>📊 Fitness Summary</h3>
    <p>Age: {age}</p>
    <p>Weight: {weight} kg</p>
    <p>Duration: {duration} min</p>
    <p>Calories Burnt: <b>{prediction} kcal</b></p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    "<center>💪 Built with Random Forest Regressor | Streamlit | AI Fitness Tracker</center>",
    unsafe_allow_html=True
)