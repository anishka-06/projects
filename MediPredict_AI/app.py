
import streamlit as st
import joblib
import pandas as pd
import textwrap
from pathlib import Path

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="MediPredict AI | Holographic",
    page_icon="💜",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "diabetes_model.pkl"

# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()

# ---------------- HOLOGRAPHIC CSS ----------------
st.markdown(textwrap.dedent("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 10%, #26105a 0%, transparent 35%),
        radial-gradient(ellipse at 85% 30%, #102b58 0%, transparent 35%),
        linear-gradient(135deg, #050611, #0a0b20 55%, #09051b);
    color: #f5f2ff;
    font-family: 'Poppins', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: #ffffff !important;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(28px, 4vw, 48px);
    font-weight: 800;
    letter-spacing: 2px;
    background: linear-gradient(90deg, #ffffff, #bd8aff, #65e5ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 0 25px #9c4dff55;
}

.hero-subtitle {
    color: #aaa8d0;
    font-size: 14px;
    letter-spacing: 2px;
}

.glass-card {
    background: linear-gradient(135deg, #ffffff12, #a35cff08);
    border: 1px solid #a77aff55;
    border-radius: 22px;
    padding: 24px;
    box-shadow: 0 0 25px #813bff18, inset 0 0 20px #ffffff05;
    backdrop-filter: blur(15px);
}

.metric-label {
    color: #aaa6d0;
    font-size: 12px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.metric-value {
    color: #ffffff;
    font-family: 'Orbitron', sans-serif;
    font-size: 29px;
    font-weight: 700;
    margin-top: 8px;
    text-shadow: 0 0 15px #a65cff;
}

.neon-line {
    height: 2px;
    background: linear-gradient(90deg, transparent, #a65cff, #55dfff, transparent);
    box-shadow: 0 0 12px #9c4dff;
    margin: 18px 0;
}

.holo-heart {
    width: 190px;
    height: 190px;
    margin: 12px auto;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    background: radial-gradient(circle, #a32bff30, #0b0c25 68%);
    border: 2px solid #bd79ff;
    box-shadow: 0 0 25px #9c43ff, 0 0 65px #6325ff55,
                inset 0 0 30px #9c43ff55;
    animation: hologram 2.5s ease-in-out infinite;
}

.heart-symbol {
    font-size: 88px;
    color: #ff4bce;
    text-shadow: 0 0 15px #ff40ca, 0 0 40px #a52bff;
    animation: heartbeat 1.2s infinite;
}

@keyframes heartbeat {
    0%, 100% { transform: scale(1); }
    15% { transform: scale(1.15); }
    30% { transform: scale(1); }
    45% { transform: scale(1.10); }
}

@keyframes hologram {
    0%, 100% { box-shadow: 0 0 25px #9c43ff, 0 0 55px #6325ff55; }
    50% { box-shadow: 0 0 40px #bd79ff, 0 0 85px #6325ffaa; }
}

.ecg-box {
    background: #090c22;
    border: 1px solid #5d55c9;
    border-radius: 16px;
    padding: 15px;
    box-shadow: 0 0 20px #603eff25;
    overflow: hidden;
}

.ecg-svg {
    width: 100%;
    height: 90px;
}

.ecg-path {
    fill: none;
    stroke: #52f5ff;
    stroke-width: 3;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-dasharray: 700;
    stroke-dashoffset: 700;
    animation: ecg 3s linear infinite;
    filter: drop-shadow(0 0 6px #52f5ff);
}

@keyframes ecg {
    to { stroke-dashoffset: 0; }
}

.gauge {
    width: 155px;
    height: 155px;
    border-radius: 50%;
    margin: 12px auto;
    background: conic-gradient(#56eaff 0deg, #a34dff 220deg, #272344 220deg 360deg);
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 0 0 25px #8e43ff66;
}

.gauge-inner {
    width: 126px;
    height: 126px;
    border-radius: 50%;
    background: #0b0c23;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.gauge-number {
    color: white;
    font-family: 'Orbitron', sans-serif;
    font-size: 28px;
    font-weight: 700;
}

.gauge-unit {
    color: #aaa6d0;
    font-size: 11px;
}

.stButton > button {
    background: linear-gradient(90deg, #782bdf, #326eea);
    color: white;
    border: 1px solid #b58aff;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: 700;
    box-shadow: 0 0 18px #823dff55;
    transition: 0.3s;
}

.stButton > button:hover {
    border-color: #55eaff;
    box-shadow: 0 0 28px #55eaff77;
    transform: translateY(-2px);
}

div[data-testid="stForm"] {
    background: #ffffff08;
    border: 1px solid #8653ce66;
    border-radius: 18px;
    padding: 20px;
}

div[data-testid="stNumberInput"] input {
    background: #12132c;
    color: white;
    border: 1px solid #6254a5;
    border-radius: 10px;
}

label, .stMarkdown p {
    color: #dedaf5;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #100b29, #08091b);
    border-right: 1px solid #8050c955;
}

footer {
    visibility: hidden;
}

</style>
"""), unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("""
<div style="text-align:center; padding:20px 0;">
    <div style="font-size:42px;">💜</div>
    <h2 style="font-family:Orbitron; color:#c69aff;">
        MEDIPREDICT
    </h2>
    <p style="color:#9993c9; letter-spacing:3px; font-size:11px;">
        HOLOGRAPHIC AI
    </p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Diabetes Prediction", "About Project"]
)

st.sidebar.markdown("---")
st.sidebar.caption("AI HEALTH INTELLIGENCE SYSTEM")
st.sidebar.caption("Version 2.0 | Holographic Interface")

# ---------------- HEADER ----------------
st.markdown(
    '<div class="hero-title">MEDIPREDICT AI</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="hero-subtitle">NEXT GENERATION HEALTH INTELLIGENCE</div>',
    unsafe_allow_html=True
)
st.markdown('<div class="neon-line"></div>', unsafe_allow_html=True)

# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.markdown("## ✨ Holographic Health Dashboard")
    st.caption("Your intelligent health monitoring interface")

    col1, col2 = st.columns([1.1, 1])

    with col1:
        st.markdown("""
        <div class="glass-card" style="text-align:center;">
            <div class="metric-label">HOLOGRAPHIC HEART MONITOR</div>
            <div class="holo-heart">
                <div class="heart-symbol">♥</div>
            </div>
            <div class="metric-value">72 BPM</div>
            <div style="color:#59eaff; font-size:12px; letter-spacing:2px;">
                DEMO HEART RATE DISPLAY
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="glass-card" style="text-align:center;">
            <div class="metric-label">CIRCULAR HEART RATE GAUGE</div>
            <div class="gauge">
                <div class="gauge-inner">
                    <div class="gauge-number">72</div>
                    <div class="gauge-unit">BPM</div>
                </div>
            </div>
            <div style="color:#a88aff; font-size:13px;">
                HOLOGRAPHIC MONITOR
            </div>
            <div class="neon-line"></div>
            <div class="metric-label">MONITOR STATUS</div>
            <div style="color:#54eaff; font-weight:600;">
                DEMO VISUALIZATION
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="glass-card">
        <div class="metric-label">LIVE-STYLE ECG VISUALIZATION</div>
        <br>
        <div class="ecg-box">
            <svg class="ecg-svg" viewBox="0 0 700 100"
                 preserveAspectRatio="none">
                <path class="ecg-path"
                d="M0 50 L100 50 L120 48 L135 55 L150 50
                L170 50 L185 12 L200 88 L215 35 L230 50
                L330 50 L350 48 L365 55 L380 50 L400 50
                L415 12 L430 88 L445 35 L460 50 L560 50
                L580 48 L595 55 L610 50 L630 50
                L645 12 L660 88 L675 35 L700 50"/>
            </svg>
        </div>
        <p style="text-align:center; color:#52eaff;
                  font-size:11px; letter-spacing:2px;">
            SIMULATED ECG ANIMATION
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="glass-card">
            <div class="metric-label">AI MODULE</div>
            <div class="metric-value" style="font-size:20px;">
                DIABETES
            </div>
            <p>Machine learning prediction</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="glass-card">
            <div class="metric-label">INTERFACE</div>
            <div class="metric-value" style="font-size:20px;">
                HOLOGRAM
            </div>
            <p>Futuristic health visualization</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="glass-card">
            <div class="metric-label">MODEL</div>
            <div class="metric-value" style="font-size:20px;">
                AI / ML
            </div>
            <p>Logistic Regression</p>
        </div>
        """, unsafe_allow_html=True)

    st.info("Heart-rate and ECG graphics are simulated demonstrations. No live sensor is connected.")

# ---------------- DIABETES PREDICTION ----------------
elif page == "Diabetes Prediction":

    st.markdown("## 🧬 AI Diabetes Prediction")
    st.caption("Enter the health details to generate an ML-based estimate.")

    st.markdown("""
    <div class="glass-card">
        <div class="metric-label">PATIENT DATA INPUT SYSTEM</div>
        <p>Enter all eight input values below.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with st.form("diabetes_form"):

        col1, col2 = st.columns(2)

        with col1:
            pregnancies = st.number_input(
                "Pregnancies", min_value=0, max_value=20, value=1
            )
            glucose = st.number_input(
                "Glucose Level", min_value=0.0, max_value=300.0, value=120.0
            )
            blood_pressure = st.number_input(
                "Blood Pressure", min_value=0.0, max_value=200.0, value=70.0
            )
            skin_thickness = st.number_input(
                "Skin Thickness", min_value=0.0, max_value=100.0, value=20.0
            )

        with col2:
            insulin = st.number_input(
                "Insulin", min_value=0.0, max_value=900.0, value=79.0
            )
            bmi = st.number_input(
                "BMI", min_value=0.0, max_value=80.0, value=25.0
            )
            diabetes_pedigree = st.number_input(
                "Diabetes Pedigree Function",
                min_value=0.0, max_value=3.0, value=0.5
            )
            age = st.number_input(
                "Age", min_value=1, max_value=120, value=25
            )

        submitted = st.form_submit_button(
            "✨ GENERATE AI PREDICTION",
            use_container_width=True
        )

    if submitted:

        input_data = pd.DataFrame([{
            "Pregnancies": pregnancies,
            "Glucose": glucose,
            "BloodPressure": blood_pressure,
            "SkinThickness": skin_thickness,
            "Insulin": insulin,
            "BMI": bmi,
            "DiabetesPedigreeFunction": diabetes_pedigree,
            "Age": age
        }])

        try:
            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0][1] * 100

            st.markdown("<br>", unsafe_allow_html=True)

            if prediction == 1:
                st.error("AI RESULT: Diabetes Positive")
            else:
                st.success("AI RESULT: Diabetes Negative")

            st.markdown(f"""
            <div class="glass-card" style="text-align:center;">
                <div class="metric-label">MODEL ESTIMATED POSITIVE-CLASS PROBABILITY</div>
                <div class="metric-value">{probability:.2f}%</div>
                <div class="neon-line"></div>
                <p style="color:#bdb4e8;">
                </p>
            </div>
            """, unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Prediction error: {e}")

# ---------------- ABOUT PROJECT ----------------
elif page == "About Project":

    st.markdown("## 💜 About MediPredict AI")

    st.markdown("""
    <div class="glass-card">
        <div class="metric-value">MEDIPREDICT AI</div>
        <p>
        MediPredict AI is an educational machine learning project
        designed to estimate diabetes risk using patient health data.
        </p>
        <div class="neon-line"></div>
        <div class="metric-label">TECHNOLOGIES USED</div>
        <p>Python | Streamlit | Pandas | Scikit-learn | Joblib</p>
        <div class="neon-line"></div>
        <div class="metric-label">MACHINE LEARNING MODEL</div>
        <p>Logistic Regression</p>
        <div class="neon-line"></div>
        <div class="metric-label">INTERFACE</div>
        <p>Holographic AI | Neon Purple | Glassmorphism</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
   

# ---------------- FOOTER ----------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; color:#77739f; font-size:11px;
            letter-spacing:2px;">
    MEDIPREDICT AI • HOLOGRAPHIC HEALTH INTELLIGENCE
</div>
""", unsafe_allow_html=True)
