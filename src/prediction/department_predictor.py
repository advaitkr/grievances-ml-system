import joblib

department_model = joblib.load(
    "models/department/logistic.pkl"
)

department_vectorizer = joblib.load(
    "models/department/tfidf.pkl"
)


def predict_department(text):

    vector = department_vectorizer.transform(
        [text]
    )

    prediction = department_model.predict(
        vector
    )[0]

    confidence = round(
        max(
            department_model.predict_proba(
                vector
            )[0]
        ),
        4
    )

    return {
        "department": prediction,
        "confidence": confidence
    }