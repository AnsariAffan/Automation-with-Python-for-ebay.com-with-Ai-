import pytest
import logging
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage

logger = logging.getLogger(__name__)

@pytest.mark.search
@pytest.mark.regression
@pytest.mark.smoke
def test_ebay_basic_search(home_page: HomePage, search_results_page: SearchResultsPage):
    """
    E2E Test Scenario: Basic product search on eBay.
    Steps:
      1. Navigate to eBay Home Page.
      2. Type 'MacBook' into the search input.
      3. Click search.
      4. Verify that product listings are loaded.
    """
    logger.info("Starting basic search test for MacBook...")
    
    # Step 1: Open eBay Home Page
    home_page.load()
    assert "eBay" in home_page.get_title(), "EBay home page title did not match expectation."
    
    # Step 2 & 3: Search for a query
    search_query = "MacBook"
    home_page.search_for(search_query)
    
    # Step 4: Verify results contain our keyword or listings loaded
    title_after_search = search_results_page.get_title()
    logger.info(f"Page title after search: {title_after_search}")
    
    assert search_query.lower() in title_after_search.lower(), \
        f"Expected search query '{search_query}' to be in page title '{title_after_search}'."

@pytest.mark.search
@pytest.mark.regression
def test_ebay_search_autocomplete_suggestions(home_page: HomePage):
    """
    E2E Test Scenario: Autocomplete search suggestions.
    Steps:
      1. Navigate to eBay Home Page.
      2. Type partial query 'iphone' into the search bar.
      3. Wait for the suggestion dropdown to appear.
      4. Extract suggestion texts.
      5. Verify that suggestions are returned and contain relevant terms.
    """
    logger.info("Starting autocomplete suggestions test for 'iphone'...")
    
    # Step 1: Navigate to Home Page
    home_page.load()
    
    # Step 2 & 3: Type query to trigger autocomplete dropdown
    partial_query = "iphone"
    home_page.type_query_only(partial_query)
    
    # Step 4 & 5: Fetch and assert suggestions
    suggestions = home_page.get_search_suggestions()
    logger.info(f"Retrieved {len(suggestions)} suggestions: {suggestions}")
    
    assert len(suggestions) > 0, "No search autocomplete suggestions appeared."
    
    # Check that at least some suggestions contain the term (case-insensitive)
    matches = [s for s in suggestions if partial_query.lower() in s.lower()]
    assert len(matches) > 0, f"None of the suggestions matched the partial query '{partial_query}'."
