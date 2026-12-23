import pytest
import os
from playwright.sync_api import sync_playwright


url = 'https://practicetestautomation.com/practice-test-login/'


@pytest.fixture
def open_browser():
    is_ci = os.getenv('CI') == 'true'
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=is_ci
        )
        page = browser.new_page(
            no_viewport=not is_ci
        )
        page.goto(url)
        try:
            yield page
        finally:
            browser.close()
