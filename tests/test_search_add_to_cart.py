"""
test_search_add_to_cart.py
==========================
Test Suite: Search for a product and add it to the cart.

Scenarios covered
-----------------
TC-01  Successful store login via password page
TC-02  Search for a product by keyword returns results
TC-03  First search result product detail page loads correctly
TC-04  Adding the product to cart shows confirmation
TC-05  Cart count badge is updated after adding the product

No hardcoded sleeps — all waits use explicit WebDriverWait via page objects.
"""
import pytest
from pages.password_page import PasswordPage
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage

SEARCH_QUERY   = "Snowboard"


@pytest.mark.usefixtures("driver")
class TestSearchAndAddToCart:
    """
    End-to-end test: search for a product and add it to the cart.
    All test methods share one browser session (scope='class').
    """

    # Shared state populated during the test run
    _product_name: str = ""

    @pytest.fixture(autouse=True)
    def _inject_store_data(self, store_credentials):
        self.store_url = store_credentials["url"]
        self.store_password = store_credentials["password"]

    # ------------------------------------------------------------------
    # TC-01: Store password login
    # ------------------------------------------------------------------
    def test_tc01_login_with_password(self):
        """TC-01 – Entering the correct store password grants access."""
        password_page = PasswordPage(self.driver)
        password_page.open(self.store_url)
        password_page.enter_store(self.store_password)

        # After login the URL should no longer contain '/password'
        assert "/password" not in self.driver.current_url, (
            f"Login failed — still on password page. URL: {self.driver.current_url}"
        )

    # ------------------------------------------------------------------
    # TC-02: Search returns results
    # ------------------------------------------------------------------
    def test_tc02_search_returns_results(self):
        """TC-02 – Searching for '{query}' returns at least one product card."""
        home_page = HomePage(self.driver)
        home_page.search_for(SEARCH_QUERY)

        results_page = SearchResultsPage(self.driver)
        assert results_page.has_results(), (
            f"No search results found for query: '{SEARCH_QUERY}'"
        )

    # ------------------------------------------------------------------
    # TC-03: Product detail page loads
    # ------------------------------------------------------------------
    def test_tc03_product_detail_page_loads(self):
        """TC-03 – Clicking the first search result opens a valid product page."""
        results_page = SearchResultsPage(self.driver)
        results_page.click_first_product()

        product_page = ProductPage(self.driver)
        title = product_page.get_product_title()

        # Store for subsequent assertions
        TestSearchAndAddToCart._product_name = title

        assert title, "Product title is empty — product page may not have loaded."
        assert "/products/" in self.driver.current_url, (
            f"Expected a product URL. Got: {self.driver.current_url}"
        )

    # ------------------------------------------------------------------
    # TC-04: Add to cart shows confirmation
    # ------------------------------------------------------------------
    def test_tc04_add_to_cart_shows_confirmation(self):
        """TC-04 – Clicking 'Add to Cart' triggers the cart notification."""
        product_page = ProductPage(self.driver)
        product_page.add_to_cart()

        assert product_page.is_cart_notification_visible(), (
            "Cart notification/drawer did not appear after clicking 'Add to Cart'."
        )

    # ------------------------------------------------------------------
    # TC-05: Cart count is updated
    # ------------------------------------------------------------------
    def test_tc05_cart_count_is_updated(self):
        """TC-05 – The cart badge count increments to at least 1 after add."""
        product_page = ProductPage(self.driver)
        count = product_page.get_cart_item_count()

        assert count.isdigit() and int(count) >= 1, (
            f"Cart count badge shows '{count}' — expected a value ≥ 1."
        )
