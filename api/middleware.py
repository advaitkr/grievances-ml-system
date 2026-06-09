import time
import logging

from fastapi import Request

logging.basicConfig(

    filename="logs/app.log",

    level=logging.INFO,

    format="%(asctime)s - %(levelname)s - %(message)s"
)


async def log_requests(
    request: Request,
    call_next
):

    start_time = time.time()

    response = await call_next(
        request
    )

    process_time = (
        time.time() - start_time
    )

    logging.info(
        f"""
Request Method : {request.method}
Request URL    : {request.url.path}
Execution Time : {process_time:.4f}s
"""
    )

    return response