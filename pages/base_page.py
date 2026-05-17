from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

class BasePage:
    """
    Base page wrapper containing standard browser interaction utilities.
    Ensures all actions use explicit waits to eliminate timing and flakiness issues.
    """
    
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.default_timeout = 12

    def navigate(self, url: str):
        """Navigates to the specified URL."""
        self.driver.get(url)

    def wait_for_element_visible(self, locator: tuple, timeout: int = None) -> WebElement:
        """Waits until an element is present and visible on the page."""
        t = timeout or self.default_timeout
        return WebDriverWait(self.driver, t).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator: tuple, timeout: int = None) -> WebElement:
        """Waits until an element is visible and enabled for clicks."""
        t = timeout or self.default_timeout
        return WebDriverWait(self.driver, t).until(
            EC.element_to_be_clickable(locator)
        )

    def click_element(self, locator: tuple, timeout: int = None):
        """Waits for an element to be clickable and performs a click."""
        element = self.wait_for_element_clickable(locator, timeout)
        element.click()

    def type_text(self, locator: tuple, text: str, clear_first: bool = True, timeout: int = None):
        """Waits for an element to be visible, optionally clears it, and types text."""
        element = self.wait_for_element_visible(locator, timeout)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple, timeout: int = None) -> str:
        """Waits for an element to be visible and returns its text content."""
        element = self.wait_for_element_visible(locator, timeout)
        return element.text.strip()

    def get_title(self) -> str:
        """Returns the current page title."""
        return self.driver.title
