# Custom Playwright Fixtures (browser → context → page)

# Why we use our own fixtures instead of the built-in Playwright `page` fixture:

# ✔ Full Control  
#    - Choose browser type, headless/headed mode, viewport  
#    - Enable tracing, videos, screenshots, and download settings  
#    - Inject cookies/session, permissions, geolocation, API mocks  

# ✔ Better Stability & Performance  
#    - Browser launches once per session (faster)  
#    - Each test gets a fresh context/page (clean and isolated)

# ✔ Framework Flexibility  
#    - Works well with UI + API tests  
#    - Easy to add custom logic (login setup, base context config, etc.)



# NOT RECOMMENDED: Manual API fixture using sync_playwright()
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


# ---------------------------
# UI FIXTURES (pytest-playwright native)
# ---------------------------

import pytest
import allure
from playwright.sync_api import Playwright

@pytest.fixture(scope="session")
def browser(playwright: Playwright):
    """
    Launch browser once per test session.
    """
    browser = playwright.chromium.launch(headless=True)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser):
    """
    Create fresh browser context for each test.
    """
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context):
    """
    Provide a clean page for UI tests.
    """
    page = context.new_page()
    return page


# ---------------------------
# API FIXTURE (recommended)
# ---------------------------

@pytest.fixture(scope="session")
def api(playwright: Playwright):
    """
    APIRequestContext fixture using Playwright's built-in 'playwright' fixture.
    This is the proper way to do API testing in pytest with Playwright.
    """
    api_context = playwright.request.new_context()
    yield api_context
    api_context.dispose()


# ---------------------------
# AUTHENTICATED API FIXTURE (optional)
# ---------------------------

@pytest.fixture(scope="session")
def api_auth(api):
    """
    Example of authenticated API fixture.
    Modify as required for real APIs.
    """
    token = "my_fake_token_123"   # Example
    api.set_extra_http_headers({"Authorization": f"Bearer {token}"})
    return api




@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == "call" and result.failed:
        page = item.funcargs.get("page", None)
        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="UI Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
