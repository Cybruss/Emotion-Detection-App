# 🎭 Emotion Detection System (NLP)

## 📋 Project Overview
This project is a complete end-to-end Natural Language Processing (NLP) pipeline designed to identify and categorize human emotions from text. [cite_start]It was developed to fulfill the requirements of **Assignment 4** for the **Natural Language Processing** course (Spring 2026)[cite: 3, 4].

[cite_start]The system specifically targets social media-style comments and classifies them into emotional categories such as **Joy, Sadness, Anger, Fear, or Surprise**[cite: 45, 46].

---

## 🚀 Deployment Links
* **Live Web Application:** [https://huggingface.co/spaces/cybruss/emotion-detection-app](https://huggingface.co/spaces/cybruss/emotion-detection-app)
* **GitHub Repository:** [https://github.com/Cybruss/Emotion-Detection-App.git](https://github.com/Cybruss/Emotion-Detection-App.git)

---

## 🛠️ Technical Stack
* [cite_start]**Algorithm:** Multinomial Naive Bayes (MNB)[cite: 145].
* [cite_start]**Feature Extraction:** TF-IDF Vectorization[cite: 140, 363].
* [cite_start]**Preprocessing:** Regex-based cleaning, lowercase normalization, and NLTK stopword removal[cite: 136, 138, 148].
* [cite_start]**Deployment SDK:** Gradio (Modern UI components)[cite: 9, 30].
* [cite_start]**Cloud Platform:** Hugging Face Spaces[cite: 30].

---

## 📂 Project Structure & Files
[cite_start]As per the assignment guidelines, the following files are included in the submission[cite: 35]:

* [cite_start]**`Emotion_Detection_System.ipynb`**: The fully executed Jupyter Notebook containing the training pipeline[cite: 36].
* [cite_start]**`sample_emotion_data.csv`**: A structured "toy dataset" of 100 instances used for development[cite: 24, 37].
* [cite_start]**`emotion_model.pkl`**: The serialized trained machine learning model[cite: 90].
* **`tfidf_vectorizer.pkl`**: The saved TF-IDF vectorizer for consistent feature extraction[cite: 86].
* **`app.py`**: The production script for the Gradio-based web interface.

---

## 📖 How to Test the Live App
To verify the functionality of the live web application (Task 6)[cite: 31, 32]:
1.  Visit the [Hugging Face Space](https://huggingface.co/spaces/cybruss/emotion-detection-app).
2.  Input a sentence in the text box (e.g., *"I am absolutely thrilled with the results!"*).
3.  Click **Analyze Emotion**.
4.  The system will output a single-word detection (e.g., **JOY**).

---

## 👤 Developer Information
* [cite_start]**Developer Name:** Maan [cite: 64]
* [cite_start]**Institution:** COMSATS University Islamabad (Lahore Campus) [cite: 64]
* **Course:** Natural Language Processing [cite: 2]
* [cite_start]**Semester:** Spring 2026 [cite: 3]
* **CGPA:** 3.5/4.0
