import pytest
import logging
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

logger = logging.getLogger(__name__)

@pytest.mark.cart
@pytest.mark.regression
@pytest.mark.smoke
def test_ebay_add_to_cart_flow(
    home_page: HomePage,
    search_results_page: SearchResultsPage,
    product_page: ProductPage,
    cart_page: CartPage
):
    """
    E2E Test Scenario: Search product, filter by Buy It Now, select first item, add to cart, and verify.
    Steps:
      1. Load eBay home page.
      2. Search for a product (e.g., 'iPad Pro').
      3. Apply the 'Buy It Now' filter to get immediate purchase items.
      4. Select and click the first valid product listing (opens in a new tab).
      5. Switch to the product detail tab.
      6. Capture the product's title.
      7. Click 'Add to Cart' (handling dynamic overlays/redirects).
      8. Validate that the selected product's title matches the item in the cart.
    """
    logger.info("Starting eBay Add-to-Cart E2E flow...")

    # Step 1: Open eBay
    home_page.load()

    # Step 2: Search for product
    search_term = "iPad Air"
    home_page.search_for(search_term)

    # Step 3: Apply 'Buy It Now' filter for non-auction items
    logger.info("Applying 'Buy It Now' filter...")
    search_results_page.apply_buy_it_now_filter()

    # Step 4: Click the first genuine result
    logger.info("Clicking the first search result...")
    product_url = search_results_page.click_first_result()
    logger.info(f"Navigated to product details page. URL: {product_url}")

    # Step 5 & 6: Extract details on the product page (tab focus is automatically switched)
    product_title = product_page.get_product_title()
    product_price = product_page.get_product_price()
    logger.info(f"Target Product Title: '{product_title}'")
    logger.info(f"Target Product Price: '{product_price}'")

    # Step 7: Add item to the shopping cart
    logger.info("Clicking 'Add to Cart' button...")
    product_page.add_to_cart()

    # Step 8: Validate the product is present in the cart
    logger.info("Verifying the product title in the cart...")
    is_present = cart_page.is_product_in_cart(product_title)
    
    # Assert item was successfully matched in the cart list
    assert is_present, (
        f"Product '{product_title[:50]}' was not found in the shopping cart. "
        f"Actual cart items: {cart_page.get_all_cart_item_titles()}"
    )
    logger.info("Test passed: Product successfully matched and verified in the cart!")
