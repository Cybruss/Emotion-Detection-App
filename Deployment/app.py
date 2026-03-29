import gradio as gr
import joblib
import re
from nltk.corpus import stopwords
import nltk

# Initialize resources
nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Load your pre-trained model and vectorizer
model = joblib.load('emotion_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', str(text))
    text = text.lower()
    return ' '.join(word for word in text.split() if word not in stop_words)

def predict_emotion(user_input):
    if not user_input.strip():
        return "⚠️ Please enter text"
    
    cleaned = clean_text(user_input)
    features = vectorizer.transform([cleaned])
    prediction = model.predict(features)[0]
    
    # Return just the word in uppercase for impact
    return prediction.upper()

# Define a modern theme
theme = gr.themes.Soft(
    primary_hue="indigo",
    secondary_hue="blue",
    neutral_hue="slate",
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"]
)

# Build the Modern UI
with gr.Blocks(theme=theme) as demo:
    gr.Markdown(
        """
        # 🧠 Smart Emotion Analyzer
        ### Final Year Project: NLP Pipeline Deployment
        Welcome! This AI model analyzes the emotional tone of your text using Natural Language Processing.
        """
    )
    
    with gr.Row():
        with gr.Column(scale=2):
            user_input = gr.Textbox(
                label="Step 1: Enter your sentence",
                placeholder="How are you feeling today? (e.g., I'm so thrilled about this project!)",
                lines=3
            )
            submit_btn = gr.Button("Analyze Emotion", variant="primary")
            
        with gr.Column(scale=1):
            gr.Markdown("### 🔍 Prediction Result")
            output_text = gr.Label(label="Detected Emotion", show_label=False)
    
    with gr.Accordion("📖 User Guidance & Possibilities", open=False):
        gr.Markdown(
            """
            **How to use:**
            1. Type a short sentence in the box above.
            2. Click **Analyze Emotion**.
            3. The AI will output a single word representing the primary emotion.

            **Possible Outputs:**
            * ✨ **JOY**: Happiness, excitement, or success.
            * 😡 **ANGER**: Frustration or annoyance.
            * 😢 **SADNESS**: Disappointment or grief.
            * 😨 **FEAR**: Anxiety or worry.
            * 😲 **SURPRISE**: Shock or unexpected events.
            """
        )

    # Trigger prediction
    submit_btn.click(fn=predict_emotion, inputs=user_input, outputs=output_text)

if __name__ == "__main__":
    demo.launch()
