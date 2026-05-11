"""
Password Page - Handles the Shopify storefront password login.
URL: https://adnabu-store-assignment1.myshopify.com/password

Theme: Dawn (Shopify default)
The password form is directly visible (no toggle required).
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class PasswordPage(BasePage):
    """Page Object for the storefront password-protection screen."""

    URL = "https://adnabu-store-assignment1.myshopify.com/password"

    # -- Locators (Dawn theme, actual DOM inspection) --
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON  = (By.CSS_SELECTOR, "button[type='submit']")

    def open(self, url: str | None = None):
        """Navigate to the password page."""
        self.driver.get(url or self.URL)

    def enter_store(self, password: str):
        """
        Enter the store password and submit.
        Waits until the browser navigates away from the /password path.
        """
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
        # Wait until we have left the password page
        self.wait.until(lambda d: "/password" not in d.current_url)
