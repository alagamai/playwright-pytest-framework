from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def go(self, url: str):
        self.page.goto(url)

    def assert_title_contains(self, text: str):
        expect(self.page).to_have_title(text)

    def assert_title_regex(self, regex):
        expect(self.page).to_have_title(regex)

