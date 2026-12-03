from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

import locators.locators as locators
from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.login_page import LoginPage


class InventoryPage(BasePage):
    def title(self):
        return self.text(locators.TITLE)

    def sort_price_low_to_high(self):
        select_element = self.wait.until(
            EC.presence_of_element_located(locators.SORT)
        )
        Select(select_element).select_by_value("lohi")
        return self

    def prices(self):
        return [
            float(element.text.replace("$", ""))
            for element in self.elements(locators.PRICES)
        ]

    def add_item(self, item_name):
        card_locator = locators.inventory_card(item_name)

        card = self.wait.until(
            EC.presence_of_element_located(card_locator)
        )
        card.find_element(By.CSS_SELECTOR, "button").click()

        remove_button_locator = locators.remove_button_for_card(
            card_locator
        )
        self.wait.until(
            EC.presence_of_element_located(remove_button_locator)
        )
        return self

    def open_cart(self) -> CartPage:
        self.click(locators.CART_LINK)
        self.wait.until(EC.url_contains("cart.html"))
        return CartPage(self.driver)

    def logout(self) -> LoginPage:
        self.click(locators.MENU_BUTTON)
        self.click(locators.LOGOUT_LINK)
        self.wait.until(
            EC.visibility_of_element_located(locators.USERNAME)
        )
        return LoginPage(self.driver)
