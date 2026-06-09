import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


os.makedirs(
    "models/department",
    exist_ok=True
)

df = pd.read_csv(
    "data/processed/grievances_processed.csv"
)

X = df["clean_text"]

y = df["department"]

vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2)
)

X = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LogisticRegression(
    max_iter=2000
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    classification_report(
        y_test,
        predictions
    )
)

joblib.dump(
    model,
    "models/department/logistic.pkl"
)

joblib.dump(
    vectorizer,
    "models/department/tfidf.pkl"
)

print(
    "Department model trained successfully."
)