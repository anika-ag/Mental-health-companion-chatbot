# AI-Powered Student Mental Health Companion with Mood Tracking & Wellness Analytics

An intelligent, empathetic chatbot built with Streamlit and Hugging Face transformers that detects emotions from user input and provides supportive responses with coping suggestions.

## 🌟 Features

- **Transformer-based Emotion Detection**: Uses a pre-trained emotion classification model to identify emotions with high accuracy
- **Emotion Categories**: Detects 6+ emotions including sadness, joy, anger, fear, love, and surprise
- **Confidence Scoring**: Displays confidence percentage (up to 2 decimal places) for each prediction
- **Empathetic Responses**: Provides personalized, supportive messages tailored to each emotion
- **Coping Suggestions**: Offers practical coping strategies for students to manage their emotions
- **User-Friendly Interface**: Clean, minimalist design with emoji indicators for better UX
- **Production-Ready**: Optimized model loading with Streamlit caching for fast inference
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Chat History Memory**: Maintains full conversational context using Streamlit session state
- **Mood Trend Tracking**: Analyzes emotional patterns across the session
- **Wellness Score Engine**: Calculate an aggregated emotional Wellness score using heuristic-based scoring
- **Student-focused study support**: Provides academic stress management suggestions

## 🛠️ Tech Stack

- **Frontend**: Streamlit (web framework)
- **ML Model**: Transformers (Hugging Face)
- **Model Used**: `j-hartmann/emotion-english-distilroberta-base`
- **Deep Learning**: PyTorch
- **Language**: Python 3.8+

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package manager)
- ~6GB free storage for model download
- 4GB+ RAM recommended

## 🚀 Installation & Setup

### Step 1: Clone or Create the Project
```bash
# Create project directory
mkdir mental_health_chatbot
cd mental_health_chatbot
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note**: The first run will download the emotion classification model (~350MB) from Hugging Face. This is a one-time process.

## 🎯 How to Run Locally

### Start the Streamlit App
```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

### Using the App
1. **Enter your thoughts**: Type or paste text expressing your emotions or current situation
2. **Click "Analyze My Emotion"**: The AI will process your input
3. **View Results**: 
   - Detected emotion with emoji indicator
   - Confidence score (0-100%)
   - Empathetic response message
   - Personalized coping suggestion
4. **Repeat**: Enter new text to analyze multiple emotions

## 📦 Project Structure

```
mental_health_chatbot/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
└── .gitignore           # Git ignore file (optional)
```
## 🏗️ System Architecture

User Input  
↓  
Transformer-Based Emotion Classifier (Hugging Face)  
↓  
Emotion Label + Confidence Score  
↓  
Response Generator  
↓  
Mood Tracking Engine  
↓  
Wellness Score Calculator  
↓  
Streamlit UI Rendering  

The system integrates NLP-based emotion detection with session-level analytics to provide contextual mental health support.

## 📊 Emotion Categories Supported

| Emotion | Emoji | Example |
|---------|-------|---------|
| Sadness | 😢 | "I feel depressed and lonely" |
| Joy | 😊 | "I'm excited about my new project" |
| Anger | 😠 | "This is incredibly frustrating" |
| Fear | 😨 | "I'm worried about the future" |
| Love | ❤️ | "I care deeply about them" |
| Surprise | 😲 | "I didn't expect that to happen" |

## 🌐 Deployment on Streamlit Cloud

### Step 1: Prepare Your Repository
Push your project to GitHub:
```bash
git init
git add .
git commit -m "Initial commit: Mental Health Chatbot"
git remote add origin <your-repo-url>
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository, branch, and `app.py`
5. Click "Deploy"

### Step 3: Access Your App
Your app will be live at: `https://your-username-app-name.streamlit.app`

## 🔧 Configuration Options

### Change Device (CPU/GPU)
In `app.py`, line 27, modify the `device` parameter:
```python
device=-1  # CPU (default)
device=0   # GPU (if available)
```

### Customize Responses
Edit the `get_supportive_responses()` function in `app.py` to modify messages and suggestions for each emotion.

## 📝 Model Information

**Model**: `j-hartmann/emotion-english-distilroberta-base`
- **Architecture**: DistilRoBERTa (lightweight BERT variant)
- **Training Data**: English text
- **Output Classes**: 6 emotions
- **Model Size**: ~350MB
- **Inference Speed**: ~100-500ms per prediction
- **Accuracy**: ~94% on test datasets

## 🔒 Privacy & Security

- This app **does not store** user inputs
- All processing happens **locally** on your machine
- No data is sent to external servers
- Recommended for educational and personal use

## 🐛 Troubleshooting

### Issue: Model takes too long to load on first run
**Solution**: The model (~350MB) is downloaded on first use. This is normal. Subsequent runs will be instant due to Streamlit's caching.

### Issue: Out of memory error
**Solution**: 
- Close other applications to free up RAM
- Use CPU instead of GPU (already default)
- Install PyTorch CPU version only

### Issue: ImportError for transformers or torch
**Solution**: Reinstall dependencies:
```bash
pip install --upgrade transformers torch
```

### Issue: App not accessible on localhost
**Solution**: Ensure port 8501 is not blocked:
```bash
streamlit run app.py --server.port 8505
```

## 📚 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [PyTorch Documentation](https://pytorch.org/docs/)
- [Emotion Detection Research](https://arxiv.org/abs/2004.13987)

## 🤝 Contributing

To improve this chatbot:
1. Add more emotions or extend response library
2. Implement multilingual support
3. Add user feedback mechanism
4. Integrate with mental health resources APIs

## 🚀 Future Scope

- Integration with WhatsApp Business API
- Mobile application version (Flutter / React Native)
- Multi-language support (English + Hindi)
- Persistent mood tracking with database storage
- Integration with professional counseling resources
- AI-based personalized mental wellness recommendations

## 📧 Support & Contact

For questions, issues, or improvements, please refer to the project repository or contact your instructor.

## 📄 License

This project is created for educational purposes under the Edunet AI Internship Program.

---

**Built for Edunet AI Internship Project** 🎓

*Last Updated: February 2026*
