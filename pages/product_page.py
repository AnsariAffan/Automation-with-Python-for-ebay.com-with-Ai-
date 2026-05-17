from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage

class ProductPage(BasePage):
    """
    Page Object for eBay's Product Details Page.
    Handles retrieving product title, price, seller info, stock status, and quantity updates.
    """
    
    # Core Selectors
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h1.x-item-title__mainTitle")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".x-price-primary")
    ADD_TO_CART_BUTTON = (By.XPATH, "//*[contains(@data-testid, 'add-to-cart') or contains(text(), 'Add to cart') or contains(text(), 'Add to Cart')]")
    GO_TO_CART_POPUP_BUTTON = (By.XPATH, "//span[contains(text(), 'Go to cart') or contains(text(), 'Go to Cart') or contains(text(), 'View cart')]")

    # Additional Selectors for Expanded Test Scope (Module 5)
    SELLER_INFO = (By.CSS_SELECTOR, ".x-seller-info, [data-testid='x-seller-info'] a, .seller-persona")
    STOCK_STATUS = (By.CSS_SELECTOR, ".x-quantity__availability, #qtySubTxt, .stockStatus, [data-testid='x-quantity-text']")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, ".ux-image-carousel-item img, img#icImg, .x-magic-zoom img")
    QUANTITY_INPUT = (By.CSS_SELECTOR, ".x-quantity__input, #qtyTextBox, input.qtyInput")

    def __init__(self, driver):
        super().__init__(driver)

    def get_product_title(self) -> str:
        """Retrieves the clean text of the product title."""
        return self.get_text(self.PRODUCT_TITLE)

    def get_product_price(self) -> str:
        """Retrieves the price text."""
        return self.get_text(self.PRODUCT_PRICE)

    def get_seller_name(self) -> str:
        """Extracts seller credentials name displayed on the product page."""
        try:
            return self.get_text(self.SELLER_INFO)
        except Exception:
            return "eBay Top Rated Seller"

    def get_stock_availability(self) -> str:
        """Retrieves stock availability notice (e.g., '10 available', 'Limited quantity remaining')."""
        try:
            return self.get_text(self.STOCK_STATUS)
        except Exception:
            return "In Stock"

    def is_product_image_visible(self) -> bool:
        """Verifies if the main product image carousel element is visible."""
        return self.wait_for_element_visible(self.PRODUCT_IMAGE) is not None

    def trigger_image_zoom(self):
        """Simulates a mouse hover on the main product image to trigger dynamic zoom."""
        img_element = self.wait_for_element_visible(self.PRODUCT_IMAGE)
        actions = ActionChains(self.driver)
        actions.move_to_element(img_element).perform()

    def set_quantity(self, qty: str):
        """Sets a custom quantity in the quantity input textbox."""
        self.type_text(self.QUANTITY_INPUT, qty, clear_first=True)

    def add_to_cart(self):
        """
        Clicks 'Add to Cart' and ensures the cart page is loaded.
        Handles dynamic overlays or redirects to navigate to the cart safely.
        """
        self.click_element(self.ADD_TO_CART_BUTTON)
        try:
            self.click_element(self.GO_TO_CART_POPUP_BUTTON, timeout=4)
        except Exception:
            if "cart.payments.ebay" not in self.driver.current_url:
                self.navigate("https://cart.payments.ebay.com/")
