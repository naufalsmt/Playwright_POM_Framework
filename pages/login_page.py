from playwright.sync_api import expect

class LoginPage:

    def __init__(self, page):
        self.page = page

        self.login_page = page.locator('h2')
        self.user_field = page.locator('[name="username"]')
        self.password_field = page.locator('[name="password"]')
        self.login_button = page.locator('#submit')
        self.logout_button = page.get_by_role("link", name="Log out")
        self.dashboard_text = page.locator('.post-title')
        self.error_text = page.locator('#error')


    def enter_username(self, username):
        self.user_field.fill(username)


    def enter_password(self, password):
        self.password_field.fill(password)


    def click_login(self):
        self.login_button.click()


    def click_logout(self):
        self.logout_button.click()


    def verify_login_page(self):
        expect(self.login_page).to_be_visible()
        expect(self.login_page).to_have_text('Test login')


    def verify_dashboard(self):
        expect(self.dashboard_text).to_be_visible()
        expect(self.dashboard_text).to_have_text('Logged In Successfully')


    def verify_error(self):
        expect(self.error_text).to_be_visible()


    def verify_invalid_username(self):
        expect(self.error_text).to_be_visible()
        expect(self.error_text).to_have_text('Your username is invalid!')


    def verify_invalid_password(self):
        expect(self.error_text).to_be_visible()
        expect(self.error_text).to_have_text('Your password is invalid!')