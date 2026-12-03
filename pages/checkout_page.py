import locators.locators as locators
from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    def fill_first_name(self, value):
        return self.type(locators.FIRST_NAME, value)

    def fill_last_name(self, value):
        return self.type(locators.LAST_NAME, value)

    def fill_postal_code(self, value):
        return self.type(locators.POSTAL_CODE, value)

    def continue_checkout(self):
        return self.click(locators.CONTINUE_BUTTON)

    def error_text(self):
        return self.text(locators.ERROR)


class CheckoutOverviewPage(BasePage):
    def item_count(self):
        return len(self.driver.find_elements(*locators.CART_ITEMS))

    def total_text(self):
        return self.text(locators.ORDER_TOTAL)

    def finish(self):
        return self.click(locators.FINISH_BUTTON)

    def confirmation_text(self):
        return self.text(locators.COMPLETE_HEADER)
