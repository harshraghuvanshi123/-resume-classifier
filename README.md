# 📄 Resume Classifier using NLP & Machine Learning

This project predicts the job category of a resume using Natural Language Processing (NLP) and Machine Learning.

It supports **PDF resume upload** and classifies resumes into categories like:

* Data Science
* Java Developer
* Python Developer
* DevOps Engineer
* HR
* Testing
* Web Designing
* Business Analyst
* Blockchain
* Mechanical Engineer

---

## 🚀 Features

✅ Resume category prediction
✅ Supports PDF upload
✅ Uses TF-IDF vectorization
✅ Linear SVM classifier (One-Vs-Rest strategy)
✅ Streamlit web interface
✅ Real-time prediction

---

## 🧠 Machine Learning Pipeline

Resume PDF → Text Extraction → Text Cleaning → TF-IDF Vectorization → Linear SVM → Category Prediction

---

## 🛠 Tech Stack

* Python
* Scikit-learn
* Streamlit
* NLP (TF-IDF)
* PyPDF2

---

## ▶️ Run Locally

Clone repository

```
git clone https://github.com/harshraghuvanshi123/resume-classifier-nlp.git
```

Install dependencies

```
pip install -r requirements.txt
```

Run application

```
streamlit run app.py
```

---

## 📊 Model Details

Algorithm used:

```
OneVsRestClassifier + LinearSVC
```

Vectorization:

```
TF-IDF (max_features = 15000)
```

Accuracy achieved:

```
85%
```

---

## 📂 Project Structure

```
resume-classifier
│
├── app.py
├── resume_classifier.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
└── README.md
```

---

## 👨‍💻 Author

Harsh Raghuvanshi
B.Tech CSE (2027)
Machine Learning & NLP Enthusiast
