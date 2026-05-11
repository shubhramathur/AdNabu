"""
conftest.py - Pytest fixtures and cross-browser driver setup.

Supports: Chrome (default) and Firefox
Run with:  pytest --browser=firefox
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

# Store credentials (read from env vars with fallback defaults)
STORE_URL      = os.getenv("STORE_URL", "https://adnabu-store-assignment1.myshopify.com/password")
STORE_PASSWORD = os.getenv("STORE_PASSWORD", "AdNabuQA")


def pytest_addoption(parser):
    """Add --browser CLI option to pytest."""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="Target browser: chrome (default) or firefox",
    )


def _get_chromedriver_path() -> str:
    """
    webdriver-manager 4.x on some systems returns THIRD_PARTY_NOTICES instead
    of the actual chromedriver binary, and may not set the execute bit.
    We detect and fix both issues automatically.
    """
    raw_path = ChromeDriverManager().install()
    # If wdm returned the wrong file, look in the same directory for 'chromedriver'
    if os.path.basename(raw_path) != "chromedriver":
        driver_dir = os.path.dirname(raw_path)
        candidate = os.path.join(driver_dir, "chromedriver")
        if os.path.isfile(candidate):
            raw_path = candidate
    # Ensure execute permission is set
    if os.path.isfile(raw_path) and not os.access(raw_path, os.X_OK):
        os.chmod(raw_path, 0o755)
    return raw_path


def _build_chrome_driver() -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    # Uncomment for headless CI: options.add_argument("--headless=new")
    chromedriver_path = _get_chromedriver_path()
    return webdriver.Chrome(
        service=ChromeService(chromedriver_path),
        options=options,
    )


def _build_firefox_driver() -> webdriver.Firefox:
    options = webdriver.FirefoxOptions()
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    return webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install()),
        options=options,
    )


@pytest.fixture(scope="class")
def driver(request):
    """
    Provide a WebDriver instance for the chosen browser.
    Attached to the test class so all methods share one session.
    Quits automatically after all tests in the class finish.
    """
    browser_name = request.config.getoption("--browser")

    if browser_name == "chrome":
        drv = _build_chrome_driver()
    elif browser_name == "firefox":
        drv = _build_firefox_driver()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    # Implicit wait as a safety net; explicit waits are the primary mechanism
    drv.implicitly_wait(3)
    request.cls.driver = drv
    yield drv
    drv.quit()


@pytest.fixture(scope="session")
def store_credentials():
    """Return the store URL and password as a dict."""
    return {"url": STORE_URL, "password": STORE_PASSWORD}
