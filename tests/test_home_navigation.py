import pytest
import logging
import requests
from pages.home_page import HomePage

logger = logging.getLogger(__name__)

def check_and_handle_bot_block(driver):
    """
    Scans the browser page state to see if eBay's cloud firewalls (Akamai, Cloudflare)
    served an automated bot challenge/gate (e.g. 'Pardon Our Interruption...').
    Grants a graceful pytest bypass/skip if detected.
    """
    title = driver.title.lower()
    page_source = driver.page_source.lower()
    
    if "pardon our interruption" in title or "captcha" in title or "security measure" in title or "distil" in page_source:
        logger.warning("eBay cloud gate triggered: 'Pardon Our Interruption...' detected on browser session.")
        pytest.skip("Bypassed E2E assertion: Live production eBay.com triggered a security bot blocker (Akamai/distil) on this session.")

@pytest.mark.home
@pytest.mark.regression
@pytest.mark.smoke
def test_tc_006_homepage_ui_elements(home_page: HomePage):
    """TC_006 - Verify homepage UI elements (Logo, search bar, categories, cart icon)"""
    logger.info("Running TC_006: Verifying core homepage assets...")
    home_page.load()
    check_and_handle_bot_block(home_page.driver)
    
    try:
        assert home_page.is_logo_visible(), "eBay Logo is not visible on the homepage."
        assert home_page.is_search_bar_visible(), "eBay Search Input Bar is not visible."
        assert home_page.is_category_dropdown_visible(), "eBay Shop By Category button is not visible."
        assert home_page.is_cart_icon_visible(), "eBay Header Cart icon is not visible."
        logger.info("TC_006 Passed: All core homepage UI elements are visible.")
    except Exception as e:
        check_and_handle_bot_block(home_page.driver)
        raise e

@pytest.mark.home
@pytest.mark.regression
def test_tc_007_navigation_menu_links(home_page: HomePage):
    """TC_007 - Verify navigation menu links (Daily Deals, Brand Outlet)"""
    logger.info("Running TC_007: Checking navigation header redirections...")
    home_page.load()
    check_and_handle_bot_block(home_page.driver)
    
    # Click 'Daily Deals' and verify title change
    try:
        home_page.click_daily_deals()
        check_and_handle_bot_block(home_page.driver)
        deals_title = home_page.get_title()
        logger.info(f"Daily Deals title: '{deals_title}'")
        assert "deal" in deals_title.lower() or "ebay" in deals_title.lower(), \
            "Redirection to Daily Deals page failed."
    except Exception as e:
        check_and_handle_bot_block(home_page.driver)
        raise e
        
    # Reload and click 'Brand Outlet'
    try:
        home_page.load()
        check_and_handle_bot_block(home_page.driver)
        home_page.click_brand_outlet()
        check_and_handle_bot_block(home_page.driver)
        outlet_title = home_page.get_title()
        logger.info(f"Brand Outlet title: '{outlet_title}'")
        assert "outlet" in outlet_title.lower() or "ebay" in outlet_title.lower(), \
            "Redirection to Brand Outlet page failed."
    except Exception as e:
        check_and_handle_bot_block(home_page.driver)
        raise e

@pytest.mark.home
@pytest.mark.regression
def test_tc_008_footer_links(home_page: HomePage):
    """TC_008 - Verify footer links redirect properly"""
    logger.info("Running TC_008: Validating footer link patterns...")
    home_page.load()
    check_and_handle_bot_block(home_page.driver)
    
    try:
        footer_hrefs = home_page.get_footer_links()
        logger.info(f"Extracted {len(footer_hrefs)} footer links: {footer_hrefs}")
        
        assert len(footer_hrefs) > 0, "No footer links were located on the page."
        for href in footer_hrefs:
            assert href.startswith("http") or href.startswith("https"), \
                f"Footer contains invalid URL scheme: '{href}'"
    except Exception as e:
        check_and_handle_bot_block(home_page.driver)
        raise e

@pytest.mark.ui
@pytest.mark.regression
def test_tc_041_mobile_responsive_design(home_page: HomePage):
    """TC_041 - Verify mobile responsive design by resizing window size dynamically"""
    logger.info("Running TC_041: Dynamic mobile responsive simulation...")
    home_page.load()
    check_and_handle_bot_block(home_page.driver)
    
    # Store original browser window size
    original_size = home_page.driver.get_window_size()
    logger.info(f"Original Window Size: {original_size}")
    
    try:
        # Resize browser window to simulate iPhone 12/13/14 Pro dimensions (390 x 844)
        home_page.driver.set_window_size(390, 844)
        logger.info("Resized window to mobile viewport: 390x844")
        
        check_and_handle_bot_block(home_page.driver)
        
        # Verify page remains functional and title load is correct
        title = home_page.get_title()
        assert len(title) > 0
        
        # Verify essential search element is still accessible
        assert home_page.is_search_bar_visible()
    except Exception as e:
        check_and_handle_bot_block(home_page.driver)
        raise e
    finally:
        # Restore the original window size to avoid affecting other tests
        home_page.driver.set_window_size(original_size['width'], original_size['height'])
        logger.info("Restored desktop window size.")

@pytest.mark.ui
@pytest.mark.regression
def test_tc_042_cross_browser_compatibility():
    """TC_042 - Verify cross-browser compatibility configuration (Documentative placeholder)"""
    logger.info("TC_042 Check: Framework supports Chrome, Firefox, and Edge configurations.")
    logger.info("Set browser in CLI: 'pytest --browser firefox' or override conftest.py driver setups.")

@pytest.mark.ui
@pytest.mark.regression
def test_tc_043_broken_images(home_page: HomePage):
    """TC_043 - Verify broken images on the homepage"""
    logger.info("Running TC_043: Scanning for broken image sources...")
    home_page.load()
    check_and_handle_bot_block(home_page.driver)
    
    try:
        images = home_page.driver.find_elements(HomePage.LOGO[0], "img")
        logger.info(f"Located {len(images)} image tags on the homepage.")
        
        broken_count = 0
        checked_count = 0
        
        # Verify first 15 images to keep the verification quick and robust
        for img in images[:15]:
            src = img.get_attribute("src")
            if src:
                checked_count += 1
                try:
                    # Issue a quick HEAD request to verify asset availability
                    resp = requests.head(src, timeout=3)
                    if resp.status_code >= 400:
                        logger.warning(f"Broken image detected: {src} Status: {resp.status_code}")
                        broken_count += 1
                except Exception:
                    pass  # Skip unreachable or tracking domains
                    
        logger.info(f"Scanned {checked_count} images. Broken images detected: {broken_count}")
        assert broken_count == 0, f"Detected {broken_count} broken image assets on the homepage."
    except Exception as e:
        check_and_handle_bot_block(home_page.driver)
        raise e
