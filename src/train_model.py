
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from feature_extraction import extract_url_features


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"
MODEL_PATH = BASE_DIR / "models" / "best_model.pkl"


# Load dataset
print("Loading dataset...")
df = pd.read_csv(DATASET_PATH)

# Remove duplicate URLs
df = df.drop_duplicates(subset="URL").copy()

print("Dataset shape:", df.shape)


# Extract URL features
print("\nExtracting URL features...")

X = pd.DataFrame(
    df["URL"].apply(extract_url_features).tolist()
)

y = df["label"]


# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Define models
models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(max_iter=1000))
    ]),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=15,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=15,
        random_state=42,
        n_jobs=-1
    )
}


# Train and evaluate
results = {}

print("\nTraining models...\n")

for name, model in models.items():

    print(f"Training {name}...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, pos_label=0)
    recall = recall_score(y_test, predictions, pos_label=0)
    f1 = f1_score(y_test, predictions, pos_label=0)

    results[name] = {
        "model": model,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1
    }

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")
    print("-" * 40)


# Select best model based on phishing F1-score
best_name = max(results, key=lambda name: results[name]["f1"])
best_model = results[best_name]["model"]

print("\nBest model:", best_name)

# Detailed evaluation
best_predictions = best_model.predict(X_test)

print("\nClassification Report:")
print(classification_report(
    y_test,
    best_predictions,
    target_names=["Phishing", "Legitimate"],
    labels=[0, 1]
))

print("Confusion Matrix:")
print(confusion_matrix(y_test, best_predictions, labels=[0, 1]))


# Save model and feature names
joblib.dump(
    {
        "model": best_model,
        "feature_names": X.columns.tolist(),
        "best_model_name": best_name
    },
    MODEL_PATH
)

print("\nModel saved successfully!")