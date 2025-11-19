#heading = lambda self: ...
# “function_name = lambda parameters: one expression that returns a value”
# heading = lambda self: self.page.get_by_role("heading", name="Welcome")
# def heading(self):
#    return self.page.get_by_role("heading", name="Welcome")

from playwright.sync_api import expect
from pages.base_page import BasePage

class HomePage(BasePage):

    heading = lambda self: self.page.get_by_role("heading", name="Welcome to PlayDemo App")
    login_link = lambda self: self.page.get_by_role("link", name="Login")
    form_link = lambda self: self.page.get_by_role("link", name="Form")
    table_link = lambda self: self.page.get_by_role("link", name="Table")
    upload_link = lambda self: self.page.get_by_role("link", name="Upload File")
    download_link = lambda self: self.page.get_by_role("link", name="Download File")
    mock_link = lambda self: self.page.get_by_role("link", name="Mocking Page")

    def assert_home_loaded(self):
        expect(self.heading()).to_be_visible()

    def go_to_login(self):
        self.login_link().click()

    def go_to_form(self):
        self.form_link().click()

    def go_to_table(self):
        self.table_link().click()

    def go_to_upload(self):
        self.upload_link().click()

    def go_to_download(self):
        self.download_link().click()

    def go_to_mock(self):
        self.mock_link().click()

