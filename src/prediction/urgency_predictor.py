import joblib

urgency_model = joblib.load(
    "models/urgency/logistic.pkl"
)

urgency_vectorizer = joblib.load(
    "models/urgency/tfidf.pkl"
)


def predict_urgency(text):

    vector = urgency_vectorizer.transform(
        [text]
    )

    prediction = urgency_model.predict(
        vector
    )[0]

    confidence = round(
        max(
            urgency_model.predict_proba(
                vector
            )[0]
        ),
        4
    )

    return {
        "urgency": prediction,
        "confidence": confidence
    }