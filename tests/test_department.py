from src.prediction.department_predictor import (
    predict_department
)


def test_department_prediction():

    complaint = (
        "No water supply since morning"
    )

    result = predict_department(
        complaint
    )

    assert "department" in result

    assert "confidence" in result

    print(result)