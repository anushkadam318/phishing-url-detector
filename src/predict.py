
import joblib
import pandas as pd
from pathlib import Path
from urllib.parse import urlparse

from src.feature_extraction import extract_url_features


# Locate the saved model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "best_model.pkl"

# Load model and feature names
saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
feature_names = saved_data["feature_names"]


def predict_url(url):
    # Basic URL validation
    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
        raise ValueError(
            "Enter a valid URL beginning with http:// or https://"
        )

    # Extract features
    features = extract_url_features(url)

    # Arrange features in the same order used during training
    input_data = pd.DataFrame(
        [features],
        columns=feature_names
    )

    # Predict
    prediction = model.predict(input_data)[0]

    if prediction == 0:
        return "Phishing"
    else:
        return "Legitimate"



if __name__ == "__main__":

    test_urls = [
        "https://www.google.com",
        "https://www.wikipedia.org",
        "https://www.microsoft.com",
        "http://secure-login-account-verify.example.com/login"
    ]

    for url in test_urls:
        try:
            result = predict_url(url)
            print(f"URL: {url}")
            print(f"Prediction: {result}")
            print("-" * 50)

        except ValueError as error:
            print(error)
