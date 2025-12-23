import streamlit as st

# Page config
st.set_page_config(
    page_title="Contact | ASL Detection",
    page_icon="📞",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0f1a, #1a1a2d);
    color: #e0e0ff;
}

.contact-container {
    max-width: 800px;
    margin: 0 auto;
    padding: 2rem;
    background: rgba(30, 30, 50, 0.3);
    border: 1px solid rgba(100, 100, 255, 0.1);
    border-radius: 20px;
    backdrop-filter: blur(10px);
}

.contact-methods {
    display: flex;
    gap: 1rem;
    margin: 2rem 0;
    justify-content: center;
}

.contact-method {
    background: rgba(20, 20, 40, 0.4);
    border: 1px solid rgba(100, 100, 255, 0.2);
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
    transition: all 0.3s ease;
    flex: 1;
    max-width: 200px;
}

.contact-method:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0, 168, 255, 0.2);
}

.method-icon {
    font-size: 2rem;
    margin-bottom: 1rem;
    background: linear-gradient(45deg, #00ff9d, #00a8ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.method-title {
    color: #e0e0ff;
    margin-bottom: 0.5rem;
}

.method-link {
    color: #a0a0ff;
    text-decoration: none;
    transition: color 0.3s ease;
}

.method-link:hover {
    color: #00ff9d;
}

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(20, 20, 40, 0.4);
    border: 1px solid rgba(100, 100, 255, 0.2);
    color: #e0e0ff;
    border-radius: 8px;
}

@keyframes success-animation {
    0% { transform: scale(0.8); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
}

.success-message {
    background: rgba(0, 255, 157, 0.1);
    border: 1px solid rgba(0, 255, 157, 0.2);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    margin: 1rem 0;
    animation: success-animation 0.5s ease forwards;
}
</style>
""", unsafe_allow_html=True)

# Page Title
st.title("📞 Contact Us")
st.markdown("""
Have questions about our ASL Detection project? We'd love to hear from you! 
Choose your preferred way to reach out or fill out the contact form below.
""")

# Contact Methods
st.markdown("""
<div class='contact-methods'>
    <div class='contact-method'>
        <div class='method-icon'>📱</div>
        <h3 class='method-title'>WhatsApp</h3>
        <a href='https://wa.me/919130890713' target='_blank' class='method-link'>+91 9130890713</a>
    </div>
    <div class='contact-method'>
        <div class='method-icon'>📧</div>
        <h3 class='method-title'>Email</h3>
        <a href='mailto:contact@asldetection.com' class='method-link'>contact@asldetection.com</a>
    </div>
    <div class='contact-method'>
        <div class='method-icon'>👥</div>
        <h3 class='method-title'>LinkedIn</h3>
        <a href='https://linkedin.com/company/asl-detection' target='_blank' class='method-link'>Connect with us</a>
    </div>
</div>
""", unsafe_allow_html=True)

# Contact Form
st.markdown("### ✉️ Send us a Message")

with st.form("contact_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Name")
    with col2:
        email = st.text_input("Email")
    
    message = st.text_area("Message", height=150)
    submitted = st.form_submit_button("Send Message")

    if submitted:
        # Here you would typically handle the form submission
        # For demo purposes, we'll just show a success message
        st.markdown("""
        <div class='success-message'>
            ✨ Thank you for your message! We'll get back to you soon.
        </div>
        """, unsafe_allow_html=True)

# FAQ Section
st.markdown("### ❓ Frequently Asked Questions")

faq_items = [
    {
        "question": "How accurate is the ASL detection?",
        "answer": "Our system achieves over 90% accuracy in controlled environments with good lighting."
    },
    {
        "question": "Can I use this for learning ASL?",
        "answer": "Yes! Our system is designed to help both beginners and intermediate learners practice their signing skills."
    },
    {
        "question": "What technical requirements are needed?",
        "answer": "You'll need a webcam and a modern web browser. The system works best with good lighting and a clear background."
    }
]

for item in faq_items:
    with st.expander(item["question"]):
        st.write(item["answer"])

# Footer
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px; margin-top: 50px;'>
    We typically respond within 24 hours during business days.<br>
    For urgent matters, please use WhatsApp.
</div>
""", unsafe_allow_html=True)