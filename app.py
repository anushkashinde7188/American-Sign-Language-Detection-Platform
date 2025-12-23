import streamlit as st
import streamlit.components.v1 as components

# Page config
st.set_page_config(
    page_title="ASL Detection",
    page_icon="👋",
    layout="wide"
)

# Custom CSS with particle background and modern UI elements
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0f1a, #1a1a2d);
    color: #e0e0ff;
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
    100% { transform: translateY(0px); }
}

.hero-container {
    text-align: center;
    padding: 4rem 2rem;
    background: rgba(20, 20, 40, 0.4);
    border-radius: 24px;
    border: 1px solid rgba(100, 100, 255, 0.2);
    backdrop-filter: blur(10px);
    margin: 2rem 0;
    position: relative;
    overflow: hidden;
}

.hero-container::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(45deg, rgba(100, 100, 255, 0.1), rgba(100, 255, 255, 0.1));
    filter: blur(100px);
    z-index: -1;
}

.hero-title {
    font-size: 4rem;
    font-weight: 700;
    margin-bottom: 1rem;
    background: linear-gradient(45deg, #00ff9d, #00a8ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: float 6s ease-in-out infinite;
}

.hero-subtitle {
    font-size: 1.5rem;
    color: #a0a0ff;
    margin-bottom: 2rem;
}

.cta-button {
    display: inline-block;
    padding: 1rem 2rem;
    font-size: 1.2rem;
    color: #fff;
    background: linear-gradient(45deg, #00ff9d, #00a8ff);
    border: none;
    border-radius: 50px;
    cursor: pointer;
    text-decoration: none;
    transition: all 0.3s ease;
    margin: 1rem;
}

.cta-button:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0, 168, 255, 0.3);
}

.feature-card {
    background: rgba(30, 30, 50, 0.3);
    border: 1px solid rgba(100, 100, 255, 0.1);
    border-radius: 16px;
    padding: 2rem;
    margin: 1rem 0;
    transition: all 0.3s ease;
}

.feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0, 168, 255, 0.1);
}

.feature-icon {
    font-size: 2.5rem;
    margin-bottom: 1rem;
}

.testimonial-card {
    background: rgba(20, 20, 40, 0.4);
    border: 1px solid rgba(100, 100, 255, 0.2);
    border-radius: 12px;
    padding: 2rem;
    margin: 1rem 0;
    position: relative;
}

.testimonial-card::before {
    content: '"';
    position: absolute;
    top: 1rem;
    left: 1rem;
    font-size: 4rem;
    color: rgba(100, 100, 255, 0.2);
}

.quote-text {
    font-style: italic;
    color: #e0e0ff;
    margin: 1rem 0;
}

.quote-author {
    color: #a0a0ff;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class='hero-container'>
    <h1 class='hero-title'>Bridging Communication with AI 🤖✋</h1>
    <p class='hero-subtitle'>Experience real-time American Sign Language detection powered by advanced AI technology</p>
</div>
""", unsafe_allow_html=True)

# Add navigation button
col1, col2, col3 = st.columns([1,2,1])
with col2:
    if st.button("Start Signing Now ▶️", type="primary", use_container_width=True):
        st.switch_page("pages/1_detect.py")

# Features Section
st.markdown("### ✨ Key Features")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>🎯</div>
        <h3>Real-time Detection</h3>
        <p>Advanced AI model for instant sign language recognition with high accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>🔄</div>
        <h3>Multi-Hand Support</h3>
        <p>Detect and interpret signs from both hands simultaneously</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>📊</div>
        <h3>Live Analytics</h3>
        <p>Get detailed insights with confidence scores and gesture history</p>
    </div>
    """, unsafe_allow_html=True)

# How It Works Section
st.markdown("### 🔍 How It Works")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>1️⃣</div>
        <h3>Open Camera</h3>
        <p>Start your webcam with a single click</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>2️⃣</div>
        <h3>Show Gesture</h3>
        <p>Position your hands clearly in the camera view</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>3️⃣</div>
        <h3>Get Result</h3>
        <p>See real-time detection results and analytics</p>
    </div>
    """, unsafe_allow_html=True)
