from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

import locators.locators as locators
from pages.base_page import BasePage
from pages.checkout_page import CheckoutInfoPage


class CartPage(BasePage):
    def item_names(self):
        self.wait.until(
            EC.visibility_of_element_located(locators.TITLE)
        )

        return [
            item.find_element(
                By.CSS_SELECTOR, ".inventory_item_name"
            ).text
            for item in self.driver.find_elements(*locators.CART_ITEMS)
        ]

    def remove_item(self, item_name):
        row_locator = locators.cart_row(item_name)

        row = self.wait.until(
            EC.visibility_of_element_located(row_locator)
        )
        row.find_element(By.CSS_SELECTOR, "button").click()

        self.wait.until(
            EC.invisibility_of_element_located(row_locator)
        )
        return self

    def checkout(self) -> CheckoutInfoPage:
        self.click(locators.CHECKOUT_BUTTON)
        return CheckoutInfoPage(self.driver)
