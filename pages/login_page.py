from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """
    Page Object for eBay's Login / Authentication Page.
    Handles login inputs, credential submission, forgot password steps, and error checks.
    """
    
    # Locators
    EMAIL_INPUT = (By.ID, "userid")
    CONTINUE_BUTTON = (By.ID, "signin-continue-btn")
    PASSWORD_INPUT = (By.ID, "pass")
    LOGIN_BUTTON = (By.ID, "sgnBt")
    ERROR_BANNER = (By.CSS_SELECTOR, "#errf, #signin-error-msg, .inline-notice--error")
    FORGOT_PASSWORD_LINK = (By.ID, "forgot-password-link")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_email(self, email: str):
        """Enters email and clicks Continue to trigger password field."""
        self.type_text(self.EMAIL_INPUT, email)
        self.click_element(self.CONTINUE_BUTTON)

    def enter_password(self, password: str):
        """Enters password into the input field."""
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        """Submits the login form."""
        self.click_element(self.LOGIN_BUTTON)

    def perform_login(self, email: str, password: str):
        """Executes a complete login sequence."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        """Retrieves validation error text displayed on the login interface."""
        return self.get_text(self.ERROR_BANNER)

    def click_forgot_password(self):
        """Clicks the Forgot Password recovery link."""
        self.click_element(self.FORGOT_PASSWORD_LINK)
