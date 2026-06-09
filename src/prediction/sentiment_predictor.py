def predict_sentiment(text):

    text = text.lower()

    negative_words = [

        "urgent",
        "dangerous",
        "broken",
        "overflow",
        "harassing",
        "accident",
        "fire",
        "illness",
        "problem",
        "damaged",
        "crack",
        "foul",
        "suffering",
        "risk",
        "power",
        "water",
        "sewage",
        "garbage",
        "pothole",
        "mosquito",
        "unhygienic",
        "flooding"
    ]

    positive_words = [

        "fixed",
        "resolved",
        "restored",
        "improved",
        "cleaned",
        "completed",
        "working",
        "successful"
    ]

    if any(
        word in text
        for word in positive_words
    ):

        return {

            "sentiment": "Positive",

            "confidence": 0.85
        }

    if any(
        word in text
        for word in negative_words
    ):

        return {

            "sentiment": "Negative",

            "confidence": 0.95
        }

    return {

        "sentiment": "Neutral",

        "confidence": 0.75
    }