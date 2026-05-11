"""
Product Page - Handles product detail view and Add to Cart action.

Theme: Dawn (Shopify default)
After clicking "Add to Cart" the theme shows a <cart-notification> component
and updates the cart count bubble (#cart-icon-bubble) in the header.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Page Object for an individual Shopify product page."""

    # -- Locators (Dawn theme) --
    PRODUCT_TITLE     = (By.CSS_SELECTOR, ".product__title h1")
    ADD_TO_CART_BTN   = (By.CSS_SELECTOR, "button[name='add']")
    # Cart notification that slides in after adding
    CART_NOTIFICATION = (By.CSS_SELECTOR, "cart-notification")
    CART_NOTIFICATION_ACTIVE = (By.CSS_SELECTOR, "cart-notification.active")
    CART_DRAWER_OPEN = (By.CSS_SELECTOR, "cart-drawer.active, cart-drawer[open]")
    # Cart icon bubble in the header
    CART_ICON_BUBBLE  = (By.CSS_SELECTOR, "#cart-icon-bubble")

    def get_product_title(self) -> str:
        """Return the product name shown on the detail page."""
        return self.get_text(self.PRODUCT_TITLE)

    def add_to_cart(self):
        """Click Add to Cart and wait for any valid add confirmation signal."""
        self.click(self.ADD_TO_CART_BTN)
        self.wait.until(lambda d: self._has_add_confirmation())

    def is_cart_notification_visible(self) -> bool:
        """Return True if any expected add-to-cart confirmation is visible."""
        return self._has_add_confirmation()

    def _has_add_confirmation(self) -> bool:
        """Detect Dawn theme confirmation variants after Add to Cart."""
        if self.is_visible(self.CART_NOTIFICATION_ACTIVE):
            return True
        if self.is_visible(self.CART_NOTIFICATION):
            return True
        if self.is_visible(self.CART_DRAWER_OPEN):
            return True
        if "/cart" in self.driver.current_url:
            return True
        count = self.get_cart_item_count()
        return count.isdigit() and int(count) >= 1

    def get_cart_item_count(self) -> str:
        """
        Return the cart item count as a string (e.g. '1', '2').
        The Dawn theme renders the count inside #cart-icon-bubble.
        We look for any span with a numeric text content inside the bubble.
        """
        try:
            bubble = self.driver.find_element(By.CSS_SELECTOR, "#cart-icon-bubble")
            # Look for span children with numeric text
            spans = bubble.find_elements(By.TAG_NAME, "span")
            for span in spans:
                text = span.text.strip()
                if text.isdigit():
                    return text
            # Fallback for aria-label variants like "Cart 1 items"
            aria_label = bubble.get_attribute("aria-label") or ""
            digits = "".join(ch for ch in aria_label if ch.isdigit())
            if digits:
                return digits
        except Exception:
            pass
        return "0"
