from pages.base_page import BasePage

class LoginPage(BasePage):

    username = lambda self: self.page.locator("input[name='username']")
    password = lambda self: self.page.locator("input[name='password']")
    login_button = lambda self: self.page.get_by_role("button", name="Login")

    def login(self, user, pwd):
        self.username().fill(user)
        self.password().fill(pwd)
        self.login_button().click()

