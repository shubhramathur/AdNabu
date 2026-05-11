"""
Search Results Page - Handles product search results on the storefront.

Theme: Dawn (Shopify default)
Results appear in a grid. Each product card has TWO anchor tags with class
'full-unstyled-link' — one hidden (used as a full-card click area) and one
visible (the heading text). We target only the DISPLAYED product links.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    """Page Object for the Shopify search results page."""

    # -- Locators (Dawn theme) --
    # All anchor tags in product cards — we'll filter displayed ones in code
    ALL_CARD_LINKS = (By.CSS_SELECTOR, "a.full-unstyled-link")
    NO_RESULTS_MSG = (By.CSS_SELECTOR, ".search__no-results")

    def _get_first_displayed_product_link(self):
        """
        Return the first anchor element that is:
          - Visible (is_displayed() == True)
          - Points to a /products/ URL
        The Dawn theme renders duplicate anchors; only one is visible per card.
        """
        self.wait.until(EC.presence_of_element_located(self.ALL_CARD_LINKS))
        links = self.driver.find_elements(*self.ALL_CARD_LINKS)
        for link in links:
            href = link.get_attribute("href") or ""
            if "/products/" in href and link.is_displayed():
                return link
        return None

    def has_results(self) -> bool:
        """Return True if at least one visible product link is found."""
        return self._get_first_displayed_product_link() is not None

    def get_first_product_name(self) -> str:
        """Return the text of the first visible product link."""
        link = self._get_first_displayed_product_link()
        return link.text.strip() if link else ""

    def click_first_product(self):
        """
        Click the first visible product in search results and wait
        for the URL to change to a product detail page.
        """
        current_url = self.driver.current_url
        link = self._get_first_displayed_product_link()
        if link is None:
            raise RuntimeError("No displayed product links found on search results page.")
        link.click()
        self.wait.until(EC.url_changes(current_url))
        self.wait.until(EC.url_contains("/products/"))
