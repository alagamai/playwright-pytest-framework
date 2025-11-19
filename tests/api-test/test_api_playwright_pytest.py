# Playwright API Access Methods (Simple Explanation)
# --------------------------------------------------
# Playwright gives THREE different ways to make API calls.
#
# 1. page.request   ❌ NOT recommended for API testing
#    - Sends requests as if from the browser (cookies, Origin, CORS, browser headers).
#    - Many public APIs reject these → 500 errors / CORS issues / Cloudflare blocks.
#    - Use only when API calls MUST come from the browser context.
#
# 2. sync_playwright()  ❌ Not recommended inside pytest
#    - Manually starts another Playwright instance.
#    - Causes duplicate drivers, async-loop conflicts, and unstable tests.
#    - Use only for standalone Python scripts (NOT inside pytest).
#
# NOT Recommended:
# @pytest.fixture(scope="session")
# def api(request):
#     """
#     Playwright APIRequestContext fixture.
#     Provides a clean, server-side HTTP client for API testing.
#     """
#     with sync_playwright() as p:
#         context = p.request.new_context()
#         yield context
#         context.dispose()

# 3. playwright.request.new_context()   ✅ Recommended
#    - Clean, server-side API client (no browser context).
#    - Safe, stable, and works for all API testing.
#    - Fully compatible with pytest-playwright plugin.
#
# SUMMARY:
# --------
# ❌ page.request      → Do NOT use for API tests.
# ❌ sync_playwright()  → Do NOT use inside pytest tests.
# ✅ new_context()      → ALWAYS use this for API testing in Playwright.
#
# Official recommendation:
# https://playwright.dev/docs/api-testing



import allure
import pytest

BASE_URL = "https://api.zippopotam.us"
from utils.allure_api import attach_api_details

@allure.title("Verify API flow for Demo App")

@pytest.mark.api
def test_get_zip_code_info(api):

    # Custom headers
    headers = {
        "X-Custom-Header": "PlaywrightTest",
        "Content-Type": "application/json"
    }

    response = api.get(f"{BASE_URL}/us/90210", headers=headers)
    assert response.status == 200

    data = response.json()
    assert data["post code"] == "90210"
    assert data["country"] == "United States"
    assert data["places"][0]["place name"] == "Beverly Hills"
    attach_api_details("Get Zip Code Info", response, request_headers=headers)


@pytest.mark.api
def test_switch_base_url(api):
    response = api.get(f"https://api.nationalize.io?name=nathaniel")
    assert response.status == 200

    attach_api_details("Switch Base URL", response)

    # Zippopotam returns empty body for invalid zip
    attach_api_details("Switch Base URL", response)

    # assert response.text() == ""


@pytest.mark.api
def test_get_country_info(api):
    response = api.get(f"{BASE_URL}/us/90210")
    assert response.status == 200

    data = response.json()
    assert data["country abbreviation"] == "US"
    assert len(data["places"]) > 0
    attach_api_details("Get Country Info", response)


@pytest.mark.api
@pytest.mark.parametrize("zipcode, cc, country", [
    ("1601", "AR", "Argentina"),
    ("98000", "MC", "Monaco"),
    ("01000", "TR", "Turkey"),
])
def test_multiple_zipcodes(api, zipcode, cc, country):
    response = api.get(f"{BASE_URL}/{cc}/{zipcode}")
    assert response.status == 200

    data = response.json()
    attach_api_details("Multiple Zipcodes", response)
    assert data["country abbreviation"] == cc
    assert data["country"] == country
    attach_api_details("Multiple Zipcodes", response)




@pytest.mark.api
def test_post_with_custom_headers(api):
    url = "https://httpbin.org/post"

    # Custom headers
    headers = {
        "X-Custom-Header": "PlaywrightTest",
        "Content-Type": "application/json"
    }

    # JSON body data
    payload = {
        "name": "Alagamai",
        "role": "QA Engineer"
    }

    # POST request
    response = api.post(url, headers=headers, data=payload)

    # Assert HTTP status
    assert response.status == 200

    # Parse response JSON
    data = response.json()

    # Validate echoed header
    assert data["headers"]["X-Custom-Header"] == "PlaywrightTest"

    # Validate echoed JSON data
    assert data["json"]["name"] == "Alagamai"
    assert data["json"]["role"] == "QA Engineer"
    attach_api_details("POST with Custom Headers", response, request_headers=headers, request_body=payload)

@pytest.mark.api
def test_post_with_bearer_token(api):
    url = "https://httpbin.org/post"

    token = "my_test_token_123"

    response = api.post(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        data={"message": "Hello API"}
    )

    assert response.status == 200

    data = response.json()

    # Validate echoed Authorization header
    assert data["headers"]["Authorization"] == f"Bearer {token}"

    # Validate JSON body
    assert data["json"]["message"] == "Hello API"
    attach_api_details("POST with Bearer Token", response)


@pytest.mark.api
def test_put_update(api):
    url = "https://httpbin.org/put"

    payload = {"name": "Alagamai", "role": "Senior QA"}

    response = api.put(url, data=payload)

    assert response.status == 200

    data = response.json()

    assert data["json"]["name"] == "Alagamai"
    assert data["json"]["role"] == "Senior QA"
    attach_api_details("PUT Update", response, request_body=payload)


@pytest.mark.api
def test_patch_update_partial(api):
    url = "https://httpbin.org/patch"

    payload = {"role": "Lead QA"}

    response = api.patch(url, data=payload)

    assert response.status == 200

    data = response.json()

    assert data["json"]["role"] == "Lead QA"
    attach_api_details("PATCH Partial Update", response,request_body=payload)


@pytest.mark.api
def test_delete_user(api):
    url = "https://httpbin.org/delete"

    response = api.delete(url)

    assert response.status == 200

    data = response.json()

    # DELETE responses still show URL and some metadata
    assert data["url"] == url
    attach_api_details("DELETE User", response)



@pytest.mark.api
@pytest.mark.parametrize("name, role", [
    ("Alagamai", "QA Engineer"),
    ("John", "Developer"),
    ("Meena", "Manager")
])
def test_post_multiple_payloads(api, name, role):
    url = "https://httpbin.org/post"

    payload = {"name": name, "role": role}

    response = api.post(url, data=payload)

    assert response.status == 200

    data = response.json()

    assert data["json"]["name"] == name
    assert data["json"]["role"] == role
    attach_api_details(f"POST Payload - {name}", response, request_body=payload)