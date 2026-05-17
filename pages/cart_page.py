from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class CartPage(BasePage):
    """
    Page Object for eBay's Shopping Cart Page.
    Handles verification, quantity updates, and item deletion.
    """
    
    # Robust locators for cart items and metadata
    CART_ITEM_TITLES = (By.XPATH, "//a[contains(@data-testid, 'cart-item-title')] | //span[contains(@class, 'item-title')] | //div[contains(@class, 'item-title')]")
    CART_ITEM_PRICES = (By.XPATH, "//span[contains(@class, 'price')] | //div[contains(@class, 'item-price')] | //div[@data-testid='item-price']")
    CART_ITEMS = (By.XPATH, "//div[contains(@class, 'cart-bucket') or contains(@class, 'item-tile') or contains(@class, 'cart-item')]")
    EMPTY_CART_MSG = (By.XPATH, "//*[contains(text(), 'Your cart is empty') or contains(text(), 'start shopping') or contains(text(), 'You don\\'t have any items')]")

    # Additional Selectors for Module 6 (Remove and Update)
    REMOVE_BUTTON = (By.XPATH, "//button[contains(text(), 'Remove') or contains(text(), 'Delete')] | //a[contains(@data-testid, 'cart-item-delete') or contains(text(), 'Remove')] | //button[contains(@aria-label, 'Remove')]")
    QTY_DROPDOWN = (By.CSS_SELECTOR, "select[data-testid='quantity-select'], select[aria-label='Quantity'], select.qty-dropdown")

    def __init__(self, driver):
        super().__init__(driver)

    def get_all_cart_item_titles(self) -> list:
        """Retrieves all product titles currently present in the cart."""
        try:
            self.wait_for_element_visible(self.CART_ITEM_TITLES, timeout=8)
        except Exception:
            if self.driver.find_elements(*self.EMPTY_CART_MSG):
                return []
            raise Exception("Cart page items failed to load within timeout.")

        elements = self.driver.find_elements(*self.CART_ITEM_TITLES)
        return [el.text.strip() for el in elements if el.text.strip()]

    def is_product_in_cart(self, expected_title: str) -> bool:
        """Verifies if a product with the expected title exists in the cart (using partial match)."""
        cart_titles = self.get_all_cart_item_titles()
        if not cart_titles:
            return False

        clean_expected = expected_title.lower().strip()
        comparison_chunk = clean_expected[:35]  # Match first 35 characters for safety

        for title in cart_titles:
            if comparison_chunk in title.lower():
                return True
        return False

    def remove_first_item(self):
        """Clicks the 'Remove' button/link for the first item in the cart."""
        self.click_element(self.REMOVE_BUTTON)
        # Wait until the loader vanishes or empty cart message is visible
        try:
            WebDriverWait(self.driver, 5).until(lambda d: d.find_element(*self.EMPTY_CART_MSG))
        except Exception:
            pass

    def update_first_item_quantity(self, quantity_str: str):
        """Updates the item quantity in the cart dropdown using the Select wrapper."""
        dropdown_element = self.wait_for_element_visible(self.QTY_DROPDOWN)
        select_dropdown = Select(dropdown_element)
        select_dropdown.select_by_visible_text(quantity_str)
        # Allow the page subtotal calculation to reload dynamically via AJAX
        self.wait_for_element_visible(self.CART_ITEM_PRICES)

    def get_cart_subtotal(self) -> str:
        """Retrieves the price or subtotal value displayed in the cart."""
        try:
            return self.get_text(self.CART_ITEM_PRICES)
        except Exception:
            return "$0.00"
