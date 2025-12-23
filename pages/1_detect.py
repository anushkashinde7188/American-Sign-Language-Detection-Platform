import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
from utils.cvfpscalc import CvFpsCalc
from model.keypoint_classifier.keypoint_classifier import KeyPointClassifier
import csv

# Page config
st.set_page_config(
    page_title="Live Detection | ASL Detection",
    page_icon="🎥",
    layout="wide"
)

# Custom CSS for this page
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0f1a, #1a1a2d);
    color: #e0e0ff;
}

.detection-result {
    background: rgba(20, 20, 40, 0.4);
    border: 1px solid rgba(100, 100, 255, 0.2);
    border-radius: 12px;
    padding: 20px;
    margin: 10px 0;
    box-shadow: 0 0 25px rgba(50, 50, 255, 0.15);
    animation: glow 2s infinite alternate;
}

.gesture-card {
    background: rgba(40, 40, 60, 0.5);
    padding: 10px;
    margin: 5px 0;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.confidence-bar {
    height: 6px;
    background: linear-gradient(90deg, #00ff9d var(--confidence), transparent var(--confidence));
    border-radius: 3px;
    margin-top: 5px;
}
</style>
""", unsafe_allow_html=True)

# Page header
st.title("🎥 Live ASL Detection")
st.markdown("""
Detect and interpret ASL gestures in real-time with our advanced AI model. 
Position your hands clearly in the camera view for best results.
""")

# Initialize detection components
def init_detector():
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.5,
    )
    keypoint_classifier = KeyPointClassifier()
    
    with open('model/keypoint_classifier/keypoint_classifier_label.csv', 
              encoding='utf-8-sig') as f:
        keypoint_classifier_labels = csv.reader(f)
        keypoint_classifier_labels = [
            row[0] for row in keypoint_classifier_labels
        ]
    return hands, keypoint_classifier, keypoint_classifier_labels

# Main app layout
col1, col2 = st.columns([2, 1])

with col1:
    """Video feed and control buttons container"""
    with st.container():
        st.markdown('<div class="video-container">', unsafe_allow_html=True)
        video_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)

    
    col1_1, col1_2, _ = st.columns([1, 1, 2])
    with col1_1:
        start_button = st.button("▶️ Start Detection", key="start", use_container_width=True)
    with col1_2:
        stop_button = st.button("⏹️ Stop Detection", key="stop", use_container_width=True)

with col2:
    st.markdown("### 📊 Live Results")
    left_hand_placeholder = st.empty()
    right_hand_placeholder = st.empty()
    
    st.markdown("### 📈 Statistics")
    stats_container = st.container()
    with stats_container:
        fps_text = st.empty()
        confidence_text = st.empty()

# Initialize components
hands, keypoint_classifier, keypoint_classifier_labels = init_detector()
cvFpsCalc = CvFpsCalc(buffer_len=10)
fps = 0

# Detection loop
if start_button:
    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        fps = cvFpsCalc.get()
        ret, image = cap.read()
        if not ret:
            break

        image = cv2.flip(image, 1)
        debug_image = image.copy()
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        image.flags.writeable = False
        results = hands.process(image)
        image.flags.writeable = True

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Convert landmarks to point history
                landmark_list = []
                for landmark in hand_landmarks.landmark:
                    landmark_list.append([landmark.x, landmark.y])
                
                # Convert to relative coordinates
                base_x, base_y = landmark_list[0][0], landmark_list[0][1]
                for i in range(len(landmark_list)):
                    landmark_list[i][0] = landmark_list[i][0] - base_x
                    landmark_list[i][1] = landmark_list[i][1] - base_y
                
                # Flatten and normalize
                flat_landmark_list = [coord for point in landmark_list for coord in point]
                max_value = max(map(abs, flat_landmark_list))
                normalized_landmark_list = [coord/max_value for coord in flat_landmark_list]
                
                # Predict gesture
                hand_sign_id = keypoint_classifier(normalized_landmark_list)
                
                # Get handedness
                handedness = results.multi_handedness[results.multi_hand_landmarks.index(hand_landmarks)]
                hand_type = handedness.classification[0].label
                
                # Update results based on hand type
                gesture = keypoint_classifier_labels[hand_sign_id]
                confidence = handedness.classification[0].score
                
                
                
                # Update hand placeholders
                if hand_type == "Left":
                    left_hand_placeholder.markdown(f"""
                    <div class='detection-result left-hand'>
                        👈 Left Hand: <strong>{gesture}</strong>
                        <div class='confidence-bar' style='--confidence: {confidence*100}%'></div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    right_hand_placeholder.markdown(f"""
                    <div class='detection-result right-hand'>
                        👉 Right Hand: <strong>{gesture}</strong>
                        <div class='confidence-bar' style='--confidence: {confidence*100}%'></div>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Draw landmarks
                mp.solutions.drawing_utils.draw_landmarks(
                    debug_image,
                    hand_landmarks,
                    mp.solutions.hands.HAND_CONNECTIONS
                )
        
        
        
        # Update stats
        fps_text.markdown(f"<div class='stats'>FPS: {fps:.1f}</div>", unsafe_allow_html=True)
        
        # Show video feed
        video_placeholder.image(debug_image, channels="BGR")
        
        if stop_button:
            break

    cap.release()
    hands.close()

# Reset placeholders when stopped
left_hand_placeholder.markdown(
    "<div class='detection-result left-hand'>👈 Left Hand: <strong>Not Detected</strong></div>",
    unsafe_allow_html=True
)
right_hand_placeholder.markdown(
    "<div class='detection-result right-hand'>👉 Right Hand: <strong>Not Detected</strong></div>",
    unsafe_allow_html=True
)
fps_text.markdown(
    f"<div class='stats'>FPS: {fps:.1f}</div>",
    unsafe_allow_html=True
)