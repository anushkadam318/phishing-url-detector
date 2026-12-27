
import streamlit as st
from src.predict import predict_url

# Page configuration
st.set_page_config(
    page_title="Phishing URL Detector",
    page_icon="🔐",
    layout="centered"
)

# Header
st.title("🔐 Phishing URL Detector")

st.markdown(
    "### Machine Learning Based URL Analysis"
)

st.write(
    "Analyze URL characteristics to identify potentially "
    "phishing links using a trained Machine Learning model."
)

st.divider()

# URL input form
with st.form("url_form"):
    url = st.text_input(
        "Enter URL",
        placeholder="https://www.example.com"
    )

    submitted = st.form_submit_button(
        "🔍 Analyze URL",
        use_container_width=True
    )

# Display prediction
if submitted:

    if not url.strip():
        st.warning("Please enter a URL first.")

    else:
        try:
            with st.spinner("Analyzing URL..."):
                result = predict_url(url.strip())

            st.subheader("Analysis Result")

            if result == "Phishing":
                st.error(
                    "⚠️ Potential Phishing URL Detected!"
                )
                st.write(
                    "This URL has characteristics associated "
                    "with phishing links. Avoid interacting "
                    "with it unless independently verified."
                )

            else:
                st.success(
                    "✅ Classified as Legitimate"
                )
                st.write(
                    "The model classified this URL as legitimate. "
                    "This does not guarantee that the website is safe."
                )

        except ValueError as error:
            st.warning(str(error))

st.divider()

# About section
with st.expander("About this project"):
    st.write(
        "This project uses URL-based feature extraction "
        "and Machine Learning classification to identify "
        "potential phishing URLs."
    )

    st.write(
        "The trained model was selected after comparing "
        "Logistic Regression, Decision Tree and Random Forest."
    )

# Disclaimer
st.caption(
    "Disclaimer: Predictions are model estimates, not security "
    "guarantees. URLs are analyzed locally and are never visited "
    "by this application."
)
