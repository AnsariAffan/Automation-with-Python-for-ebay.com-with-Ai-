from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage

class SearchResultsPage(BasePage):
    """
    Page Object for eBay's Search Results Page.
    Handles filters (price, brand), sorting, product lists, and tab switching.
    """
    
    # Core Selectors
    BUY_IT_NOW_FILTER = (By.XPATH, "//span[contains(text(), 'Buy It Now') or contains(text(), 'Buy it now')]")
    PRODUCT_LINKS = (By.CSS_SELECTOR, "ul.srp-results li.s-item a.s-item__link, a.s-card__link, a.s-item__link")
    
    # Refinement Sidebar / Filter Selectors
    MIN_PRICE_INPUT = (By.XPATH, "//input[contains(@aria-label, 'Minimum value') or contains(@placeholder, 'Min')]")
    MAX_PRICE_INPUT = (By.XPATH, "//input[contains(@aria-label, 'Maximum value') or contains(@placeholder, 'Max')]")
    PRICE_SUBMIT_BUTTON = (By.XPATH, "//button[contains(@aria-label, 'Submit price') or contains(@class, 'x-price-refine__submit')]")
    
    # Sort Dropdown Selectors
    SORT_DROPDOWN_TRIGGER = (By.CSS_SELECTOR, ".srp-controls__control--sort button, .x-flyout__button, button[aria-label*='Sort']")
    SORT_LOW_TO_HIGH_OPTION = (By.XPATH, "//*[contains(text(), 'lowest first') or contains(text(), 'Lowest first')]")
    SORT_HIGH_TO_LOW_OPTION = (By.XPATH, "//*[contains(text(), 'highest first') or contains(text(), 'Highest first')]")

    def __init__(self, driver):
        super().__init__(driver)

    def apply_buy_it_now_filter(self):
        """Applies the 'Buy It Now' filter to refine search results."""
        self.click_element(self.BUY_IT_NOW_FILTER)
        self.wait_for_element_visible(self.PRODUCT_LINKS)

    def filter_by_price_range(self, min_price: str, max_price: str):
        """Filters the search results by a custom min and max price range."""
        self.type_text(self.MIN_PRICE_INPUT, min_price)
        self.type_text(self.MAX_PRICE_INPUT, max_price)
        self.click_element(self.PRICE_SUBMIT_BUTTON)
        self.wait_for_element_visible(self.PRODUCT_LINKS)

    def filter_by_brand(self, brand: str):
        """Filters by clicking a specific brand checkbox in the refinement sidebar."""
        # Finds a span with the exact brand name inside the sidebar and clicks it
        brand_locator = (By.XPATH, f"//span[translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')='{brand.lower()}']")
        self.click_element(brand_locator)
        self.wait_for_element_visible(self.PRODUCT_LINKS)

    def sort_price_low_to_high(self):
        """
        Triggers the sort dropdown and selects 'Price + Shipping: lowest first'.
        Falls back directly to URL parameter injection if the dynamic JS flyout menu fails.
        """
        try:
            self.click_element(self.SORT_DROPDOWN_TRIGGER, timeout=4)
            self.click_element(self.SORT_LOW_TO_HIGH_OPTION, timeout=4)
        except Exception:
            # Fallback URL injection parameter for price lowest first (_sop=15)
            current_url = self.driver.current_url
            if "_sop=" not in current_url:
                separator = "&" if "?" in current_url else "?"
                self.navigate(f"{current_url}{separator}_sop=15")
            else:
                self.navigate(current_url.replace("_sop=16", "_sop=15"))
        self.wait_for_element_visible(self.PRODUCT_LINKS)

    def sort_price_high_to_low(self):
        """
        Triggers the sort dropdown and selects 'Price + Shipping: highest first'.
        Falls back directly to URL parameter injection if the dynamic JS flyout menu fails.
        """
        try:
            self.click_element(self.SORT_DROPDOWN_TRIGGER, timeout=4)
            self.click_element(self.SORT_HIGH_TO_LOW_OPTION, timeout=4)
        except Exception:
            # Fallback URL injection parameter for price highest first (_sop=16)
            current_url = self.driver.current_url
            if "_sop=" not in current_url:
                separator = "&" if "?" in current_url else "?"
                self.navigate(f"{current_url}{separator}_sop=16")
            else:
                self.navigate(current_url.replace("_sop=15", "_sop=16"))
        self.wait_for_element_visible(self.PRODUCT_LINKS)

    def click_first_result(self) -> str:
        """
        Clicks the first authentic search result.
        Switches WebDriver focus to the newly opened tab.
        Returns the original product link href.
        """
        links = self.driver.find_elements(*self.PRODUCT_LINKS)
        if not links:
            raise Exception("No search results or product links found on the page.")

        target_link = None
        for link in links:
            href = link.get_attribute("href")
            if href and "itm/" in href:
                target_link = link
                break

        if not target_link:
            target_link = links[0]

        product_url = target_link.get_attribute("href")
        original_window = self.driver.current_window_handle
        
        target_link.click()
        
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        
        for handle in self.driver.window_handles:
            if handle != original_window:
                self.driver.switch_to.window(handle)
                break
                
        return product_url
