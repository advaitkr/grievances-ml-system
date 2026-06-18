from src.prediction.sentiment_predictor import (
    predict_sentiment
)


def test_negative_sentiment():

    complaint = (
        "No water supply since morning urgent action needed"
    )

    result = predict_sentiment(
        complaint
    )

    assert result["sentiment"] == "Negative"

    assert "confidence" in result


def test_positive_sentiment():

    complaint = (
        "Water supply restored successfully and issue fixed"
    )

    result = predict_sentiment(
        complaint
    )

    assert result["sentiment"] == "Positive"

    assert "confidence" in result


def test_neutral_sentiment():

    complaint = (
        "Water department acknowledged the complaint"
    )

    result = predict_sentiment(
        complaint
    )

    assert result["sentiment"] == "Neutral"

    assert "confidence" in result