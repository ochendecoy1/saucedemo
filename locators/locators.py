# config/locators.py
from selenium.webdriver.common.by import By


# Общие
TITLE = (By.CSS_SELECTOR, ".title")
ERROR = (By.CSS_SELECTOR, "[data-test='error']")

# Корзина
CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
CHECKOUT_BUTTON = (By.ID, "checkout")

# Форма оформления заказа
FIRST_NAME = (By.ID, "first-name")
LAST_NAME = (By.ID, "last-name")
POSTAL_CODE = (By.ID, "postal-code")
CONTINUE_BUTTON = (By.ID, "continue")

# Обзор заказа
ORDER_TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
FINISH_BUTTON = (By.ID, "finish")
COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

# Каталог
SORT = (By.CSS_SELECTOR, ".product_sort_container")
INVENTORY_ITEMS = (By.CSS_SELECTOR, ".inventory_item")
PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
MENU_BUTTON = (By.ID, "react-burger-menu-btn")
LOGOUT_LINK = (By.ID, "logout_sidebar_link")

# Вход
USERNAME = (By.ID, "user-name")
PASSWORD = (By.ID, "password")
LOGIN_BUTTON = (By.ID, "login-button")


def cart_row(item_name):
    return (
        By.XPATH,
        "//div[contains(@class, 'cart_item')]"
        f"[.//*[contains(@class, 'inventory_item_name') "
        f"and normalize-space()='{item_name}']]",
    )


def inventory_card(item_name):
    return (
        By.XPATH,
        "//div[contains(concat(' ', normalize-space(@class), ' '), "
        "' inventory_item ')]"
        f"[.//*[contains(@class, 'inventory_item_name') "
        f"and normalize-space()='{item_name}']]",
    )


def remove_button_for_card(card_locator):
    return (
        By.XPATH,
        f"{card_locator[1]}//button[normalize-space()='Remove']",
    )
