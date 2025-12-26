import streamlit as st
from content_analysis import analyze_content
from url_analysis import analyze_urls
from ml_model import predict_email

st.title("🔐 Phishing Email Detection System")

email_text = st.text_area("Paste Email Content")

if st.button("Analyze Email"):
    st.subheader("ML Prediction")
    st.write(predict_email(email_text))

    st.subheader("URL Analysis")
    analyze_urls(email_text)

    st.subheader("Content Analysis")
    analyze_content(email_text)
