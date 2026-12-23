import csv

import pytest
from pages.login_page import LoginPage


def invalid_username_data():
    with open('test_data/login_data.csv', 'r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        return [
            (
                row["Username"],
                row["Password"]
            )
            for row in reader
            if row["Test_Type"] == 'Invalid_password'
        ]


@pytest.mark.parametrize(
    'Username, Password',
    invalid_username_data()
)
def test_invalid_password(open_browser, Username, Password):
    login_page = LoginPage(open_browser)
    login_page.enter_username(Username)
    login_page.enter_password(Password)
    login_page.click_login()
    login_page.verify_invalid_password()