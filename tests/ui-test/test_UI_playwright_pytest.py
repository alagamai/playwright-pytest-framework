import re
# explicitly importing pytest to use markers or help functions
from playwright.sync_api import Page, expect
from playwright.sync_api._generated import Playwright
from pathlib import Path
import pytest
import allure

@allure.title("Verify UI flow for Demo App")
@allure.feature("UI Tests")
@allure.story("Homepage Validation")

@pytest.mark.ui
def test_full_app_flow(page: Page):
    # Home
    page.goto("http://localhost:5001/")
    # expect(page).to_have_title(re.compile("PlayDemo"))
    expect(page.get_by_role("heading", name="Welcome to PlayDemo App1")).to_be_visible()


    # Login
@pytest.mark.ui
def test_login(playwright: Playwright):
    # use this when you want to launch browser manually
    # eg: choose browser type, headless or headed, firefox, webkit etc
    # otherwise use the 'page' fixture directly
    # use this when you want to switch browser types or testing types api or web
    # page fixture uses chromium headless by default

    chromium = playwright.chromium.launch()
    context = chromium.new_context()
    page = context.new_page()


    page.goto("http://localhost:5001/")
    page.get_by_role("link", name="Login").click()
    page.locator("input[name='username']").fill("alagamai")
    page.locator("input[name='password']").fill("test123")
    page.get_by_role("button", name="Login").click()

    # Form page
@pytest.mark.ui
def test_form_page(page: Page):
    page.goto("http://localhost:5001/")
    page.get_by_role("link", name="Form").click()
    expect(page.get_by_role("heading", name="Sample Form")).to_be_visible()
    # expect(page).to_have_title(re.compile("Sample Form"))
    page.locator("input[name='name']").fill("name")
    page.locator("input[name='email']").fill("email@gmail.com")
    page.get_by_role("button", name="Submit").click()

    # Table page
@pytest.mark.regression
def test_table_page(page: Page):
    page.goto("http://localhost:5001/")
    page.get_by_role("link", name="Table").click()
    page.get_by_role("cell", name="Admin").click()

@pytest.mark.regression
def test_simple_table(page: Page):
    page.goto("http://localhost:5001/")
    page.get_by_role("link", name="Table").click()
    table = page.get_by_role("table")
   
   
    # Columns (use th)
    columns = table.locator("th").count()
    print("Columns:", columns)
    for c in range(columns):
        header = table.locator("th").nth(c).inner_text()
        print(f"Column {c+1} Header:", header)

    # Rows
    rows = table.locator("tr").count()
    print("Rows:", rows)

    # Row-by-row contents
    for r in range(rows):
        row = table.locator("tr").nth(r)
        values = row.locator("th, td").all_inner_texts()
        print(f"Row {r+1}:", values)


@pytest.mark.ui
def test_upload_page(page):

    # --- 1. Register dialog handler FIRST ---
    dialog_messages = []

    def on_dialog(dialog):
        dialog_messages.append(dialog.message)
        print(dialog.message)   # Properly indented inside the function
        dialog.accept()

    page.on("dialog", on_dialog)

    # --- 2. Go to Upload page ---
    page.goto("http://localhost:5001/upload")

    # --- 3. Upload file using ABSOLUTE PATH ---
    file_path = Path("sample-app/sample.txt").resolve()

    page.get_by_role("button", name="Choose File").click()
    page.get_by_role("button", name="Choose File").set_input_files(str(file_path))
    #page.get_by_role("button", name="Upload").click()
    expect(page.get_by_role("button", name="Upload")).to_be_visible()

    page.get_by_role("button", name="Upload").click()

    #page.once("dialog", lambda dialog: dialog.accept())

    # --- 5. Print captured messages ---
    print("Dialogs:", dialog_messages)

    # If you want to check content of second dialog specifically:
    if len(dialog_messages) > 1:
        print("Second dialog content:", dialog_messages[1])

    # Download page
@pytest.mark.regression
def test_download_page(page: Page):
    page.goto("http://localhost:5001/") 
    with page.expect_download() as download_info:
        page.get_by_role("link", name="Download File").click()
    download = download_info.value
    download.save_as("downloads/sample.txt")

    # Mock page
@pytest.mark.smoke
def test_mock_page(page: Page):
    page.goto("http://localhost:5001/")
    page.get_by_role("link", name="Mocking Page").click()
    expect(page.get_by_role("heading", name="Mocking Test Page")).to_be_visible()

