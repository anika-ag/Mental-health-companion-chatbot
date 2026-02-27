"""
AI-Powered Mental Health Companion Chatbot for Students
A Streamlit application that detects emotions from user text and provides empathetic responses.
"""

import streamlit as st
from transformers import pipeline
from typing import Dict, Tuple
import warnings

warnings.filterwarnings('ignore')


# ============================================================================
# CONFIGURATION & INITIALIZATION
# ============================================================================

def initialize_emotion_classifier():
    """
    Load the pre-trained emotion classification model from Hugging Face.
    Uses caching to load the model only once.
    """
    return pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base",
        device=-1  # Use CPU; set to 0 for GPU
    )


def get_supportive_responses() -> Dict[str, Dict[str, str]]:
    """
    Define empathetic responses and coping suggestions for each emotion.
    """
    return {
        "sadness": {
            "emoji": "😢",
            "message": "I'm really sorry you're feeling this way. You're not alone. Many students go through challenging moments, and it's okay to feel sad sometimes.",
            "suggestion": "Try journaling your thoughts, calling a trusted friend, or speaking with a counselor. Remember, this feeling is temporary."
        },
        "joy": {
            "emoji": "😊",
            "message": "That's wonderful to hear! I'm so glad you're experiencing joy and positive emotions.",
            "suggestion": "Keep doing what makes you happy. Share your happiness with others and celebrate these moments!"
        },
        "anger": {
            "emoji": "😠",
            "message": "I understand anger can feel overwhelming and intense. It's a valid emotion that many people experience.",
            "suggestion": "Try deep breathing exercises, physical activity, or stepping away for a moment to cool down. Writing can help too."
        },
        "fear": {
            "emoji": "😨",
            "message": "It's okay to feel scared sometimes. Fear is a natural response to challenges and uncertainties.",
            "suggestion": "Ground yourself by focusing on your surroundings. Take slow, deep breaths and remind yourself that you're safe."
        },
        "love": {
            "emoji": "❤️",
            "message": "That's beautiful and heartwarming. Love and connection are wonderful parts of life.",
            "suggestion": "Share your appreciation with someone today. Express gratitude to those who matter to you."
        },
        "surprise": {
            "emoji": "😲",
            "message": "That sounds unexpected! Surprise can be exciting and brings new perspectives.",
            "suggestion": "Take a moment to process your feelings. Allow yourself to experience and understand this new situation."
        },
        "neutral": {
            "emoji": "😐",
            "message": "Thank you for sharing. Your feelings are valid, regardless of intensity.",
            "suggestion": "Reflect on what you're experiencing and consider what you might need at this moment."
        }
    }


def classify_emotion(text: str, classifier) -> Tuple[str, float]:
    """
    Classify the emotion of the input text using the pre-trained model.
    
    Args:
        text: Input text to classify
        classifier: The emotion classification pipeline
        
    Returns:
        Tuple of (emotion_label, confidence_score)
    """
    results = classifier(text)
    emotion = results[0]['label']
    confidence = results[0]['score']
    
    return emotion, confidence


def format_confidence_percentage(confidence: float) -> str:
    """Format confidence score as percentage with 2 decimal places."""
    return f"{confidence * 100:.2f}%"


# ============================================================================
# STREAMLIT APP CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Mental Health Companion Chatbot",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
        textarea{
            font-size: 16px !important;
        }
        button{
            font-size: 16px !important;
            padding: 0.6em 1em !important;
        }
        @media (max-width: 768px) {
            .main-title {
                font-size: 1.8em !important;
            }
        }
        .main-title {
            font-size: 2.5em;
            color: #2E86AB;
            text-align: center;
            margin-bottom: 0.5em;
            font-weight: bold;
        }
        .subtitle {
            font-size: 1.1em;
            color: #666666;
            text-align: center;
            margin-bottom: 2em;
        }
        .emotion-box {
            background-color: #E8F4F8;
            padding: 1.5em;
            border-radius: 10px;
            border-left: 5px solid #2E86AB;
            margin: 1em 0;
        }
        .footer {
            text-align: center;
            color: #999999;
            font-size: 0.9em;
            margin-top: 3em;
            padding-top: 2em;
            border-top: 1px solid #EEEEEE;
        }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# MAIN STREAMLIT APP
# ============================================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "emotion_history" not in st.session_state:
    st.session_state.emotion_history = []

# Title and Description
st.markdown('<div class="main-title">🧠 Mental Health Companion</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Your supportive AI companion for emotional well-being</div>',
    unsafe_allow_html=True
)

st.write("""
This chatbot uses advanced AI to understand your emotions and provide supportive responses. 
Share what's on your mind, and let's work through it together.
""")

st.divider()

# Load the emotion classification model (cached for performance)
@st.cache_resource
def load_classifier():
    return initialize_emotion_classifier()

# User Input Section
st.subheader("📝 Share Your Thoughts")
user_text = st.text_area(
    label="What's on your mind today?",
    placeholder="Type your message here... (e.g., 'I'm feeling stressed about my exams')",
    height=120,
    label_visibility="collapsed"
)

# Analysis Button
analyze_button = st.button(
    label="🔍 Analyze My Emotion",
    use_container_width=True,
    type="primary"
)

st.divider()

# Process and Display Results
if analyze_button:
    if not user_text.strip():
        st.warning("⚠️ Please enter some text to analyze.")
    else:
        # Load classifier and get predictions
        classifier = load_classifier()
        emotion_label, confidence_score = classify_emotion(user_text, classifier)

        #Store in session memory
        st.session_state.chat_history.append(("user", user_text))
        st.session_state.emotion_history.append(emotion_label.lower())

        # Wellness scoring logic
        score_map = {
            "joy": 2,
            "love": 2,
            "neutral": 0,
            "sadness": -2,
            "anger": -2,
            "fear": -1
        }

        from collections import Counter
        if st.session_state.emotion_history:
            mood_count = Counter(st.session_state.emotion_history)
            dominant_count = mood_count.most_common(1)[0][0]
            st.info(f"📊 Your dominant mood so far: **{dominant_count.capitalize()}**")
        
        wellness_score = sum(score_map.get(e, 0) for e in st.session_state.emotion_history)

        st.metric("🌿 Wellness Score", wellness_score)

        if wellness_score < 0:
            st.warning("⚠️ Your recent emotions suggest you may be under stress. Consider taking a short break.")
        elif wellness_score > 3:
            st.success("🌟 You seem to be in a positive emotional state overall!")

        # Get responses
        responses = get_supportive_responses()
        emotion_response = responses.get(
            emotion_label.lower(),
            responses["neutral"]
        )
        
        # Display Results
        st.success("✅ Analysis Complete!")
        
        # Emotion Detection Result
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                label="Detected Emotion",
                value=f"{emotion_response['emoji']} {emotion_label.capitalize()}"
            )
        with col2:
            st.metric(
                label="Confidence Score",
                value=format_confidence_percentage(confidence_score)
            )
        
        st.divider()
        
        # Empathetic Message
        st.info(f"**💬 My Response:**\n\n{emotion_response['message']}")
        st.session_state.chat_history.append(("bot", emotion_response['message']))
        
        # Coping Suggestion
        st.markdown("""
            <div class="emotion-box">
                <strong>💡 Coping Suggestion:</strong><br/>
                {}
            </div>
        """.format(emotion_response['suggestion']), unsafe_allow_html=True)
        
        st.divider()
        
        st.subheader("💬 Conversation History")

        for sender, message in st.session_state.chat_history:
            if sender == "user":
                st.markdown(f"🧑 **You:** {message}")
            else:
                st.markdown(f"🤖 **Bot:** {message}")

        # Additional Resources (Info Box)
        st.info(
            "**📚 Remember:** If you're struggling, please reach out to your school counselor, "
            "a trusted friend, or a mental health professional. You're not alone!"
        )

# Footer
st.markdown(
    '<div class="footer">Built for Edunet AI Internship Project</div>',
    unsafe_allow_html=True
)
