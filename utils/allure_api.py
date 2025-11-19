import json
import allure


def attach_api_details(name: str, response, request_headers=None, request_body=None):
    """Attach request and response info to Allure."""

        # ----- Status Code -----
    allure.attach(
        str(response.status),
        name=f"{name} - Status Code",
        attachment_type=allure.attachment_type.TEXT
    )

    # ----- Request Headers -----
    if request_headers:
        allure.attach(
            json.dumps(request_headers, indent=2),
            name=f"{name} - Request Headers",
            attachment_type=allure.attachment_type.JSON
        )

    # ----- Request Body -----
    if request_body:
        allure.attach(
            json.dumps(request_body, indent=2),
            name=f"{name} - Request Body",
            attachment_type=allure.attachment_type.JSON
        )

    # ----- Response Headers -----
    allure.attach(
        json.dumps(response.headers, indent=2),
        name=f"{name} - Response Headers",
        attachment_type=allure.attachment_type.JSON
    )

    # ----- Response Body -----
    allure.attach(
        response.text(),
        name=f"{name} - Response Body",
        attachment_type=allure.attachment_type.JSON
    )


    # ----- Response Time -----
    try:
        timing = response.timing
        response_time_ms = timing["responseEnd"] - timing["startTime"]
        allure.attach(
            f"{response_time_ms:.2f} ms",
            name=f"{name} - Response Time",
            attachment_type=allure.attachment_type.TEXT
        )
    except Exception:
        # Some endpoints lack full timing info — avoid crashing test
        allure.attach(
            "Not Available",
            name=f"{name} - Response Time",
            attachment_type=allure.attachment_type.TEXT
        )