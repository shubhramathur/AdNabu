"""
Home Page - Handles navigation and search on the main storefront.

Theme: Dawn (Shopify default)
Search is toggled via a <summary> element with class 'header__icon--search'.
The input appears at id='Search-In-Modal'.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object for the AdNabu store home page."""

    # -- Locators (Dawn theme, verified via DOM inspection) --
    SEARCH_TOGGLE  = (By.CSS_SELECTOR, "summary.header__icon--search")
    SEARCH_INPUT   = (By.CSS_SELECTOR, "input#Search-In-Modal")
    HEADER_LOGO    = (By.CSS_SELECTOR, ".header__heading-logo, .header__heading, .header__logo")

    def is_loaded(self) -> bool:
        """Return True if the home page header is visible."""
        return self.is_visible(self.HEADER_LOGO)

    def search_for(self, query: str):
        """
        Open the search modal, type a query, and press Enter.
        Waits for the URL to transition to the search results page.
        """
        # Click the search icon to reveal the modal input
        self.click(self.SEARCH_TOGGLE)
        # Wait for the input to be interactable
        search_input = self.wait.until(EC.element_to_be_clickable(self.SEARCH_INPUT))
        search_input.clear()
        search_input.send_keys(query)
        search_input.send_keys(Keys.RETURN)
        # Wait for the search results URL
        self.wait_for_url_contains("search")
