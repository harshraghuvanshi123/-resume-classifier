import streamlit as st
import pickle
import re
import PyPDF2


# Load trained model
model = pickle.load(open("resume_classifier.pkl", "rb"))
tfidf = pickle.load(open("tfidf_vectorizer.pkl", "rb"))


# Resume cleaning function
def clean_resume(text):

    text = str(text).lower()

    text = re.sub(r'<.*?>', ' ', text)

    text = re.sub(r'http\S+|www\S+', ' ', text)

    text = re.sub(r'\S+@\S+', ' ', text)

    text = re.sub(r'[^a-zA-Z0-9+#.]', ' ', text)

    text = " ".join(text.split())

    return text


# Extract text from PDF
def extract_text_from_pdf(file):

    reader = PyPDF2.PdfReader(file)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


# Streamlit UI
st.title("📄 Resume Category Classifier ")


uploaded_file = st.file_uploader(
    "Upload Resume (PDF format)",
    type=["pdf"]
)


if uploaded_file is not None:

    resume_text = extract_text_from_pdf(uploaded_file)

    cleaned_text = clean_resume(resume_text)

    vector = tfidf.transform([cleaned_text])

    prediction = model.predict(vector)

    st.success(f"✅ Predicted Category: {prediction[0]}")