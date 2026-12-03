import locators.locators as locators
from config.settings import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    def open_login(self):
        return self.open(BASE_URL)

    def enter_username(self, username):
        return self.type(locators.USERNAME, username)

    def enter_password(self, password):
        return self.type(locators.PASSWORD, password)

    def submit(self):
        return self.click(locators.LOGIN_BUTTON)

    def login(self, username, password):
        return (
            self.open_login()
            .enter_username(username)
            .enter_password(password)
            .submit()
        )

    def error_text(self):
        return self.text(locators.ERROR)
