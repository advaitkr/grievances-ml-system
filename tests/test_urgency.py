from src.prediction.urgency_predictor import (
    predict_urgency
)


def test_urgency_prediction():

    complaint = (
        "Transformer burned whole street no power urgent action needed"
    )

    result = predict_urgency(
        complaint
    )

    assert "urgency" in result

    assert "confidence" in result

    print(result)