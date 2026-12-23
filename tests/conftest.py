import pytest
from playwright.sync_api import sync_playwright


url = 'https://practicetestautomation.com/practice-test-login/'


@pytest.fixture
def open_browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto(url)
        try:
            yield page
        finally:
            context.close()
            browser.close()
