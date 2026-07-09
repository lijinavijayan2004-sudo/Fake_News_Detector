import joblib
import numpy as np
from utils.preprocessing import preprocess_text

# Load model and vectorizer only once
model = joblib.load("saved_model/fake_news_model.pkl")
vectorizer = joblib.load("saved_model/vectorizer.pkl")


def predict_news(news_text):
    """
    Predict whether a news article is Fake or Real.

    Returns:
        prediction (str): "Fake News" or "Real News"
        confidence (float): Confidence percentage
    """

    # Clean the input
    cleaned_text = preprocess_text(news_text)

    # Convert to TF-IDF
    vector = vectorizer.transform([cleaned_text])

    # Prediction
    prediction = model.predict(vector)[0]

    # Confidence
    if hasattr(model, "decision_function"):
        score = model.decision_function(vector)[0]

        # Convert SVM score into an approximate probability
        confidence = 1 / (1 + np.exp(-abs(score)))
        confidence = float(confidence * 100)

    elif hasattr(model, "predict_proba"):
        confidence = float(np.max(model.predict_proba(vector)) * 100)

    else:
        confidence = 100.0

    label = "Real News" if prediction == 1 else "Fake News"

    return label, confidence