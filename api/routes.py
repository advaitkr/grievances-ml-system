from fastapi import APIRouter

from api.schemas import (
    ComplaintRequest
)

from api.services import (
    predict_grievance
)

router = APIRouter()


@router.get("/")
def health_check():

    return {

        "status": "healthy",

        "service":
            "Government Grievance AI System"
    }


@router.post("/predict")
def predict_complaint(
    request: ComplaintRequest
):

    result = predict_grievance(
        request.complaint
    )

    return result


@router.post("/classify")
def classify_department(
    request: ComplaintRequest
):

    result = predict_grievance(
        request.complaint
    )

    return {

        "department":
            result["department"],

        "confidence":
            result[
                "department_confidence"
            ]
    }


@router.post("/sentiment")
def sentiment_analysis(
    request: ComplaintRequest
):

    result = predict_grievance(
        request.complaint
    )

    return {

        "sentiment":
            result["sentiment"],

        "confidence":
            result[
                "sentiment_confidence"
            ]
    }


@router.post("/urgency")
def urgency_detection(
    request: ComplaintRequest
):

    result = predict_grievance(
        request.complaint
    )

    return {

        "urgency":
            result["urgency"],

        "confidence":
            result[
                "urgency_confidence"
            ]
    }


@router.get("/model/info")
def model_info():

    return {

        "department_model":
            "Logistic Regression + TFIDF",

        "sentiment_model":
            "Rule Based",

        "urgency_model":
            "Logistic Regression + TFIDF",

        "version":
            "1.0.0"
    }