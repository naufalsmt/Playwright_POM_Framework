import pytest, requests


def test_broken_url(open_browser):
    open_browser.broken_urls = 0
    links = open_browser.locator('a').all()
    for link in links:
        url = link.get_attribute('href')
        if url and url.startswith('https'):
            req = requests.get(url, timeout=5)
            status_code = req.status_code
            if status_code >= 400:
                open_browser.broken_urls += 1
                print('Broken url:', url, status_code)
    print('Total broken url:', open_browser.broken_urls)