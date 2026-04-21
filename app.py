import streamlit as st
import joblib
import numpy as np

# Page config
st.set_page_config(page_title="✨ Price Predictor", page_icon="💎", layout="centered")

# 🔥 Custom CSS with Background Image + Stylish UI
st.markdown("""
<style>

/* Full background with image + overlay */
.stApp {
    background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
                url("https://www.bing.com/images/search?view=detailV2&ccid=EsJAZsrB&id=CD3DD2434EA408B8E04B1C689A8DF13429057C4F&thid=OIP.EsJAZsrBGRS4erHMjXQqYwHaEK&mediaurl=https%3a%2f%2fcurrentaffairs.adda247.com%2fwp-content%2fuploads%2fmultisite%2fsites%2f5%2f2025%2f09%2f06123100%2fList-of-Ancient-Trade-Routes-of-India-Know-About-Them-1.png&exph=675&expw=1200&q=+images+for+trade+in+olden+times+and+current+time&FORM=IRPRST&ck=D57A0A9E8F39C9EE0E302280F4DF3A5D&selectedIndex=12&itb=0");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/* Title */
.title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: #ffffff;
    text-shadow: 2px 2px 15px rgba(0,0,0,0.7);
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #f1f1f1;
    margin-bottom: 30px;
}

/* Glass card */
.box {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(15px);
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 8px 30px rgba(0,0,0,0.4);
}

/* Button */
.stButton>button {
    background: linear-gradient(90deg, #ff6a00, #ee0979);
    color: white;
    font-size: 16px;
    border-radius: 12px;
    padding: 10px 20px;
    border: none;
}

.stButton>button:hover {
    transform: scale(1.05);
    transition: 0.3s;
}

/* Result animation */
@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.05); }
    100% { transform: scale(1); }
}

</style>
""", unsafe_allow_html=True)

# Load model
model = joblib.load("model.pkl")

# Title
st.markdown('<div class="title">💎 Commodity Price Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">✨ Predict prices in a cool & interactive way ✨</div>', unsafe_allow_html=True)

# Input section
st.markdown('<div class="box">', unsafe_allow_html=True)
st.write("### 🎯 Enter Values")

col1, col2 = st.columns(2)

with col1:
    price_3m_avg = st.number_input("🌊 3M Avg")
    price_12m_avg = st.number_input("🔥 12M Avg")
    price_60m_avg = st.number_input("🚀 60M Avg")
    volatility = st.number_input("⚡ Volatility")
    mom = st.number_input("📉 MoM")

with col2:
    yoy = st.number_input("📈 YoY")
    year = st.number_input("🗓 Year", step=1)
    month = st.number_input("📅 Month", min_value=1, max_value=12)
    lag1 = st.number_input("⏪ Lag1")
    lag3 = st.number_input("⏪ Lag3")
    lag6 = st.number_input("⏪ Lag6")

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Prediction
if st.button("✨ Predict Now"):
    input_data = np.array([[price_3m_avg, price_12m_avg, price_60m_avg,
                            volatility, mom, yoy, year, month,
                            lag1, lag3, lag6]])

    prediction = model.predict(input_data)

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(90deg, #00c6ff, #0072ff);
            padding:30px;
            border-radius:20px;
            text-align:center;
            font-size:28px;
            font-weight:bold;
            color:white;
            box-shadow: 0px 5px 20px rgba(0,0,0,0.4);
            animation: pulse 1.5s infinite;
        ">
            🎉 Predicted Price: {prediction[0]:.2f}
        </div>
        """,
        unsafe_allow_html=True
    )