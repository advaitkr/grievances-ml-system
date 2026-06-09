from fastapi import FastAPI

from api.routes import (
    router
)

from api.middleware import (
    log_requests
)

app = FastAPI(

    title=
    "AI-Driven Citizen Grievance System",

    description=
    "Department Classification, Sentiment Analysis and Urgency Detection",

    version="1.0.0"
)

app.middleware("http")(
    log_requests
)

app.include_router(

    router,

    prefix="/api/v1",

    tags=["Grievance AI"]
)


@app.get("/")
def root():

    return {

        "message":
            "Welcome to AI Grievance System",

        "swagger":
            "/docs"
    }