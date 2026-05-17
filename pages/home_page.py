from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    """
    Page Object for the eBay Landing Page.
    Handles searching, navigation, UI elements checks, auto-suggest, and footer verification.
    """
    
    # Core Search Locators
    SEARCH_INPUT = (By.ID, "gh-ac")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "#gh-btn, #gh-search-btn")
    SUGGESTION_CONTAINER = (By.CSS_SELECTOR, "ul.ui-autocomplete")
    SUGGESTION_ITEMS = (By.CSS_SELECTOR, "li[id^='ebay-ac-suggestion-'], li.ui-menu-item")

    # Core Homepage UI Locators
    LOGO = (By.CSS_SELECTOR, "#gh-la, #gh-logo, img#gh-logo, a#gh-la")
    SHOP_BY_CATEGORY = (By.CSS_SELECTOR, "#gh-shop-a, button#gh-shop-a, #gh-shop")
    CART_ICON = (By.CSS_SELECTOR, "#gh-cart, .gh-cart-icon, a[aria-label*='cart'], a[aria-label*='Cart']")
    
    # Navigation Links
    DAILY_DEALS_LINK = (By.XPATH, "//a[contains(text(), 'Daily Deals') or contains(text(), 'Deals')]")
    BRAND_OUTLET_LINK = (By.XPATH, "//a[contains(text(), 'Brand Outlet') or contains(text(), 'Outlet')]")
    HELP_CONTACT_LINK = (By.XPATH, "//a[contains(text(), 'Help & Contact') or contains(text(), 'Help')]")
    
    # Footer
    FOOTER_CONTAINER = (By.ID, "glbfooter")
    FOOTER_LINKS = (By.CSS_SELECTOR, "#glbfooter a")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.ebay.com/"

    def load(self):
        """Navigates directly to the eBay home page."""
        self.navigate(self.url)

    def search_for(self, query: str):
        """Types the search query and submits the search."""
        self.type_text(self.SEARCH_INPUT, query)
        self.click_element(self.SEARCH_BUTTON)

    def type_query_only(self, query: str):
        """Types a search query without clicking search, triggering the autocomplete dropdown."""
        self.type_text(self.SEARCH_INPUT, query)
        # Give the dropdown a moment to render via explicit visibility check
        self.wait_for_element_visible(self.SUGGESTION_CONTAINER)

    def get_search_suggestions(self) -> list:
        """Retrieves a list of all suggestion strings currently displayed in the autocomplete menu."""
        container = self.wait_for_element_visible(self.SUGGESTION_CONTAINER)
        items = container.find_elements(*self.SUGGESTION_ITEMS)
        return [item.text.strip() for item in items if item.text.strip()]

    def is_logo_visible(self) -> bool:
        """Checks if the eBay main logo is visible."""
        return self.wait_for_element_visible(self.LOGO) is not None

    def is_search_bar_visible(self) -> bool:
        """Checks if the search input bar is visible."""
        return self.wait_for_element_visible(self.SEARCH_INPUT) is not None

    def is_category_dropdown_visible(self) -> bool:
        """Checks if the Shop By Category menu dropdown is visible."""
        return self.wait_for_element_visible(self.SHOP_BY_CATEGORY) is not None

    def is_cart_icon_visible(self) -> bool:
        """Checks if the header shopping cart icon is visible."""
        return self.wait_for_element_visible(self.CART_ICON) is not None

    def click_daily_deals(self):
        """Clicks the 'Daily Deals' navigation link."""
        self.click_element(self.DAILY_DEALS_LINK)

    def click_brand_outlet(self):
        """Clicks the 'Brand Outlet' navigation link."""
        self.click_element(self.BRAND_OUTLET_LINK)

    def click_help_contact(self):
        """Clicks the 'Help & Contact' navigation link."""
        self.click_element(self.HELP_CONTACT_LINK)

    def get_footer_links(self) -> list:
        """
        Retrieves up to 10 sample footer anchor elements' href attributes.
        Limited to 10 to keep link-checking tests highly performant.
        """
        self.wait_for_element_visible(self.FOOTER_CONTAINER)
        elements = self.driver.find_elements(*self.FOOTER_LINKS)
        # Return unique, non-empty, and limited href targets
        hrefs = []
        for el in elements:
            href = el.get_attribute("href")
            if href and href not in hrefs:
                hrefs.append(href)
            if len(hrefs) >= 10:
                break
        return hrefs
