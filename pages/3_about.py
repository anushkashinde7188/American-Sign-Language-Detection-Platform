import streamlit as st
import os
from PIL import Image

# Page config
st.set_page_config(
    page_title="About | ASL Detection",
    page_icon="ℹ️",
    layout="wide"
)

# Function to get image path
def get_image_path(image_path):
    if image_path.startswith('http'):
        return image_path
    else:
        # Get the absolute path of the current file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Go up one level to the root directory
        root_dir = os.path.dirname(current_dir)
        # Join with the image path
        return os.path.join(root_dir, image_path)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: #0a0a0f;
    color: #e0e0ff;
}

.team-section {
    padding: 2rem 0;
    max-width: 1200px;
    margin: 0 auto;
}

.section-title {
    text-align: center;
    font-size: 2.5rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.5rem;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.title-underline {
    width: 200px;
    height: 4px;
    margin: 0 auto 3rem auto;
    background: linear-gradient(90deg, 
        #FF3366,
        #FF33FF,
        #33FFFF
    );
    border-radius: 2px;
}

.team-container {
    display: flex;
    flex-direction: row;
    justify-content: center;
    align-items: flex-start;
    gap: 2rem;
    flex-wrap: nowrap;
    width: 100%;
    max-width: 1000px;
    margin: 0 auto;
}

.team-card {
    flex: 0 0 auto;
    width: 280px;
    background: rgba(20, 20, 35, 0.7);
    border-radius: 16px;
    overflow: hidden;
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    border: 1px solid rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    transform: translateY(0);
}

.team-card:hover {
    transform: translateY(-15px);
    box-shadow: 0 15px 30px rgba(0, 255, 255, 0.2);
    border-color: rgba(0, 255, 255, 0.3);
}

.profile-pic {
    width: 100%;
    height: 280px;
    position: relative;
    overflow: hidden;
}

.profile-pic img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.team-card:hover .profile-pic img {
    transform: scale(1.1);
}

.profile-pic::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(180deg,
        rgba(20, 20, 35, 0) 0%,
        rgba(20, 20, 35, 0.8) 100%
    );
    opacity: 0;
    transition: opacity 0.3s ease;
}

.team-card:hover .profile-pic::after {
    opacity: 1;
}

.member-info {
    padding: 1.5rem;
    text-align: center;
    position: relative;
    background: linear-gradient(180deg, 
        rgba(20, 20, 35, 0) 0%,
        rgba(20, 20, 35, 1) 100%
    );
}

.member-name {
    color: #fff;
    font-size: 1.25rem;
    font-weight: 600;
    margin: 0;
    text-transform: uppercase;
    letter-spacing: 1px;
    transition: color 0.3s ease;
}

.team-card:hover .member-name {
    color: #00ffff;
}

.member-role {
    color: #33FFFF;
    font-size: 0.9rem;
    margin-top: 0.5rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    opacity: 0.9;
    transition: opacity 0.3s ease;
}

.team-card:hover .member-role {
    opacity: 1;
}

@media (max-width: 960px) {
    .team-container {
        flex-wrap: wrap;
        justify-content: center;
    }
    
    .team-card {
        flex: 0 0 calc(50% - 1rem);
        min-width: 250px;
    }
}

@media (max-width: 640px) {
    .team-card {
        flex: 0 0 100%;
        max-width: 320px;
    }
    
    .section-title {
        font-size: 2rem;
    }
}
</style>
""", unsafe_allow_html=True)

# Create columns for the team section
st.markdown('<h1 class="section-title">Meet Our Team</h1>', unsafe_allow_html=True)
st.markdown('<div class="title-underline"></div>', unsafe_allow_html=True)

# Create three columns for the cards
col1, col2, col3 = st.columns(3)

# Team members data
team_members = [
    {
        "name": "Abhishek Somase",
        "role": "Project Lead",
        "image": "assets/abhi.jpg",
        "bio": "Final year student specializing in Computer Vision and AI."
    },
    {
        "name": "Sarah Johnson",
        "role": "ML Engineer",
        "image": "assets/abhi.jpg",
        "bio": "Frontend specialist focused on user experience."
    },
    {
        "name": "Michael Chen",
        "role": "UI Developer",
        "image": "assets/abhi.jpg",
        "bio": "Expert in gesture recognition systems."
    }
]

# Render team members in columns
for col, member in zip([col1, col2, col3], team_members):
    with col:
        st.markdown("""
        <div class="team-card">
        """, unsafe_allow_html=True)
        
        # Handle image display
        if member['image'].startswith('http'):
            st.image(member['image'], use_container_width=True)
        else:
            image_path = get_image_path(member['image'])
            image = Image.open(image_path)
            st.image(image, use_container_width=True)
        
        st.markdown(f"""
            <div class="member-info">
                <h3 class="member-name">{member['name']}</h3>
                <div class="member-role">{member['role']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Project Goals Section
st.markdown("### 🎯 Our Goals")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background: rgba(30, 30, 50, 0.3); padding: 2rem; border-radius: 16px;'>
        <h4>Mission</h4>
        <p>To make sign language learning more accessible and interactive through the power of artificial intelligence and computer vision technology.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background: rgba(30, 30, 50, 0.3); padding: 2rem; border-radius: 16px;'>
        <h4>Vision</h4>
        <p>Creating a world where communication barriers are broken down through innovative technology solutions.</p>
    </div>
    """, unsafe_allow_html=True)

# Technology Stack
st.markdown("### 🛠️ Technology Stack")
col1, col2, col3, col4 = st.columns(4)

tech_stack = [
    {"name": "MediaPipe", "description": "Hand landmark detection"},
    {"name": "TensorFlow", "description": "Deep learning model"},
    {"name": "OpenCV", "description": "Image processing"},
    {"name": "Streamlit", "description": "Web interface"}
]

for col, tech in zip([col1, col2, col3, col4], tech_stack):
    with col:
        st.markdown(f"""
        <div style='background: rgba(30, 30, 50, 0.3); padding: 1.5rem; border-radius: 16px; text-align: center;'>
            <h4>{tech['name']}</h4>
            <p style='color: #a0a0ff;'>{tech['description']}</p>
        </div>
        """, unsafe_allow_html=True)