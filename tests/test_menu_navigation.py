import pytest
from pages.menu_pages import MenuPages
from playwright.sync_api import expect


def test_menu_navigation(open_browser):
    menu = MenuPages(open_browser)
    menu.navigate_home('Hello')
    menu.navigate_practice('Practice')
    menu.navigate_course('Courses')
    menu.navigate_workshop()
    expect(open_browser).to_have_url('https://dmytro-shyshkin.kit.com/ai-workshop')
    open_browser.go_back()
    expect(open_browser).to_have_url('https://practicetestautomation.com/courses/')
    menu.navigate_blog('Published by')
    menu.navigate_contact_page('Contact')

