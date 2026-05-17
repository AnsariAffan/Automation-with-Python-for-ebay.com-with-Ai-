import os
import time
from selenium.webdriver.remote.webdriver import WebDriver

def take_element_screenshot(element, file_name: str, folder: str = "screenshots") -> str:
    """
    Captures a screenshot of a specific element and saves it to the target folder.
    """
    if not os.path.exists(folder):
        os.makedirs(folder)
    
    path = os.path.join(folder, f"{file_name}_{int(time.time())}.png")
    element.screenshot(path)
    return path

def capture_page_screenshot(driver: WebDriver, test_name: str, folder: str = "screenshots") -> str:
    """
    Saves a full browser screenshot labeled with the current test name and timestamp.
    Used for tracking and debugging test failures in production reporting.
    """
    if not os.path.exists(folder):
        os.makedirs(folder)
        
    safe_name = "".join([c if c.isalnum() or c in ("-", "_") else "_" for c in test_name])
    path = os.path.join(folder, f"failure_{safe_name}_{int(time.time())}.png")
    driver.save_screenshot(path)
    return path

def clean_price_string(price_str: str) -> float:
    """
    Helper utility to clean currency strings and convert to a clean float.
    Example: '$1,249.99' -> 1249.99
    """
    if not price_str:
        return 0.0
    try:
        # Strip currency symbols and commas
        clean_str = price_str.replace("$", "").replace(",", "").strip()
        # Handle ranges (e.g. '$10.00 to $15.00') by picking the first rate
        if " to " in clean_str:
            clean_str = clean_str.split(" to ")[0].strip()
        return float(clean_str)
    except ValueError:
        return 0.0

def check_and_handle_bot_block(driver: WebDriver):
    """
    Scans the browser page state to see if eBay's cloud firewalls (Akamai, Cloudflare)
    served an automated bot challenge/gate (e.g. 'Pardon Our Interruption...').
    Grants a graceful pytest bypass/skip if detected.
    """
    import pytest
    import logging
    logger = logging.getLogger(__name__)
    
    title = driver.title.lower()
    page_source = driver.page_source.lower()
    
    if "pardon our interruption" in title or "captcha" in title or "security measure" in title or "distil" in page_source:
        logger.warning("eBay cloud gate triggered: 'Pardon Our Interruption...' detected on browser session.")
        pytest.skip("Bypassed E2E assertion: Live production eBay.com triggered a security bot blocker (Akamai/distil) on this session.")

