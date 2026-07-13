import joblib

# Load trained model
model = joblib.load("models/classifier.pkl")

# Load TF-IDF vectorizer
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")


def predict_category(resume_text):
    """
    Predict resume category.
    """

    resume_vector = vectorizer.transform([resume_text])

    prediction = model.predict(resume_vector)

    return prediction[0]