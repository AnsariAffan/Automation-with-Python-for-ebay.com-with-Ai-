import os
import pytest
from selenium import webdriver
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

# Keep output clean and unbuffered
os.environ["PYTHONUNBUFFERED"] = "1"

@pytest.fixture(scope="function")
def driver():
    """
    Initializes a Chrome WebDriver instance with custom configurations.
    Uses Selenium 4's built-in Selenium Manager to handle driver downloads automatically.
    Includes custom options to resemble a normal desktop visitor and prevent easy anti-bot flagging.
    """
    options = webdriver.ChromeOptions()
    
    # Configure browser options to mimic a standard human session
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    
    # Spoof realistic desktop UA header
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
    
    # Optional headless argument configuration
    # options.add_argument("--headless=new")
    
    driver = webdriver.Chrome(options=options)
    
    yield driver
    
    # Graceful teardown
    driver.quit()

@pytest.fixture
def home_page(driver) -> HomePage:
    """Fixture to instantiate and return the HomePage object."""
    return HomePage(driver)

@pytest.fixture
def search_results_page(driver) -> SearchResultsPage:
    """Fixture to instantiate and return the SearchResultsPage object."""
    return SearchResultsPage(driver)

@pytest.fixture
def product_page(driver) -> ProductPage:
    """Fixture to instantiate and return the ProductPage object."""
    return ProductPage(driver)

@pytest.fixture
def cart_page(driver) -> CartPage:
    """Fixture to instantiate and return the CartPage object."""
    return CartPage(driver)

@pytest.fixture
def login_page(driver) -> LoginPage:
    """Fixture to instantiate and return the LoginPage object."""
    return LoginPage(driver)
