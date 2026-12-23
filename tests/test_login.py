import csv

import pytest
from pages.login_page import LoginPage


def open_data():
    with open('test_data/login_data.csv', 'r', newline='') as f:
        reader = csv.DictReader(f)
        return [
            (
                row['Username'],
                row['Password'],
                row['Expected'].lower() == 'true'
            )
            for row in reader
        ]


@pytest.mark.parametrize(
    'Username,Password,Expected',
    open_data()
)
def test_login_page(open_browser, Username,Password,Expected):
    login_page = LoginPage(open_browser)
    login_page.enter_username(Username)
    login_page.enter_password(Password)
    login_page.click_login()
    if Expected:
        login_page.verify_dashboard()
        print('\nLogin Successful')
        login_page.click_logout()
        login_page.verify_login_page()
        print('Logout Successful')
    else:
        login_page.verify_error()
        print('\nLogin Failed')



def test_invalid_username(open_browser):
    login_page = LoginPage(open_browser)
    login_page.enter_username('student12')
    login_page.enter_password('Password123')
    login_page.click_login()
    login_page.verify_invalid_username()
    print('\nInvalid username validated')


def test_invalid_password(open_browser):
    login_page = LoginPage(open_browser)
    login_page.enter_username('student')
    login_page.enter_password('Password')
    login_page.click_login()
    login_page.verify_invalid_password()
    print('\nInvalid password validated')


def test_empty_username_password(open_browser):
    login_page = LoginPage(open_browser)
    login_page.enter_username('')
    login_page.enter_password('')
    login_page.click_login()
    login_page.verify_invalid_username()
    print('\nEmpty username and password validated')
