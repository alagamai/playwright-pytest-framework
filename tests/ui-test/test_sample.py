def test_open_google(page):
    page.goto("https://google.com")
    page.get_by_role("textbox", name="Search").fill("Playwright Python")
    page.keyboard.press("Enter")
