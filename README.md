# Emotion Detection from Text

A course project that classifies the emotional tone of text using a TF-IDF representation and a Multinomial Naive Bayes model, with a Gradio interface.

## Project files

- `SP23_BCS_008_NLP_assignment_4.ipynb` — model development notebook
- `Deployment/app.py` — Gradio application
- `Deployment/requirements.txt` — Python dependencies
- `Deployment/emotion_model.pkl` and `Deployment/tfidf_vectorizer.pkl` — serialized model artifacts (when present in the checkout)

## Run the app

Requires Python 3.10 or later.

```bash
cd Deployment
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

On Windows PowerShell, activate the environment with `.venv\\Scripts\\Activate.ps1`. Gradio prints the local URL when the app starts.

The application loads the model and vectorizer from its working directory. Make sure both serialized files are present in `Deployment/` before running it. NLTK stopwords are downloaded by the app on first run.

## Notes

This is an educational text-classification project. Predictions are model outputs and should not be treated as a reliable assessment of a person's emotional state.

## Links

- [Repository](https://github.com/Cybruss/Emotion-Detection-App)
- [Gradio demo](https://huggingface.co/spaces/cybruss/emotion-detection-app)
