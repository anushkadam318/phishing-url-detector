# Phishing URL Detection System

A machine learning-based cybersecurity project that focuses on detecting potentially phishing URLs by analyzing their structural characteristics. The system extracts numerical features such as URL length, domain information, HTTPS usage, digit patterns and special characters, and uses a trained classification model to distinguish between phishing and legitimate URLs. It also includes an interactive Streamlit application that allows users to submit URLs and view the model's predictions.

## About the Project

Phishing attacks often use deceptive URLs to trick users into visiting malicious websites and sharing sensitive information.

This project explores how machine learning can help identify potentially phishing URLs by analyzing their structure and characteristics.

The application takes a URL as input, extracts numerical features from it, and uses a trained classification model to predict whether it is potentially phishing or legitimate.

The project focuses on URL-based analysis and does not access or inspect the actual website.

## Project Objectives

- Understand how phishing URLs can be identified using machine learning.
- Extract relevant features directly from URLs.
- Train and compare different classification algorithms.
- Evaluate model performance using standard classification metrics.
- Develop a simple web application for URL classification.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- Streamlit
- Joblib
- Git and GitHub

## Dataset

The project uses the **PhiUSIIL Phishing URL Dataset** from the UCI Machine Learning Repository.

Dataset: https://archive.ics.uci.edu/dataset/967/phiusiil%2Bphishing%2Burl%2Bdataset

The dataset contains phishing and legitimate URL samples. For this implementation, URL strings and their corresponding labels are used to build the training data.

## Implementation

The project follows these steps:

1. **Data Exploration:** Examined the dataset, checked missing values, class distribution and duplicate URLs.
2. **Feature Extraction:** Extracted numerical characteristics such as URL length, domain length, HTTPS usage, IP address presence, digit count, letter count and special character count.
3. **Model Training:** Trained three classification algorithms using the extracted URL features.
4. **Model Evaluation:** Compared the models using accuracy, precision, recall and F1-score.
5. **Model Selection:** Selected Random Forest based on its phishing-class F1-score.
6. **Application Development:** Built a Streamlit interface that accepts a URL and displays the model's prediction.

## Machine Learning Models

The following algorithms were implemented and compared:

- Logistic Regression
- Decision Tree
- Random Forest

### Initial Evaluation Results

The following results were obtained using a random 80:20 train-test split.

| Metric | Random Forest |
|---|---:|
| Accuracy | 99.35% |
| Precision (Phishing) | 99.74% |
| Recall (Phishing) | 98.73% |
| F1-score (Phishing) | 99.23% |

These results represent performance on the selected test split. They do not guarantee the same performance on previously unseen domains or real-world phishing URLs.

## Running the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd phishing-url-detector
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn streamlit joblib
```

### 4. Start the application

```bash
streamlit run app.py
```

## Project Structure

```text
phishing-url-detector/
│
├── app.py
├── README.md
├── dataset/
├── models/
│   └── best_model.pkl
├── notebooks/
└── src/
    ├── feature_extraction.py
    ├── train_model.py
    └── predict.py
```

## Limitations

- The system analyzes URL characteristics only; it does not inspect website content.
- Predictions may include false positives and false negatives.
- Random train-test splitting may produce optimistic performance estimates when related domains occur in both sets.
- A URL classified as legitimate is not necessarily safe.
- The current feature extraction approach is a simplified implementation.

## Future Improvements

- Evaluate the model using domain-separated train-test data.
- Improve domain and subdomain feature extraction.
- Explore explainable AI methods to understand model predictions.
- Test the model on additional and more diverse datasets.
- Improve detection of previously unseen phishing URLs.

## Disclaimer

This project is developed for educational purposes. Its predictions should not be treated as a guarantee of website safety.
