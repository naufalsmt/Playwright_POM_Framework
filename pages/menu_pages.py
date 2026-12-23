from playwright.sync_api import expect

class MenuPages:

    def __init__(self, page):
        self.page = page

        self.home_page = page.locator('#menu-item-43')
        self.practice_page = page.locator('#menu-item-20')
        self.courses_page = page.locator('#menu-item-21')
        self.workshop_page = page.locator('#menu-item-1082')
        self.blog_page = page.locator('#menu-item-19')
        self.contact_page = page.locator('#menu-item-18')
        self.page_title = page.locator('h1.post-title')
        self.blog_page_title = page.locator('.post-byline span').first


    def navigate_home(self, home_title):
        self.home_page.click()
        expect(self.page_title).to_have_text(home_title)

    def navigate_practice(self, practice_title):
        self.practice_page.click()
        expect(self.page_title).to_have_text(practice_title)

    def navigate_course(self, course_title):
        self.courses_page.click()
        expect(self.page_title).to_have_text(course_title)

    def navigate_workshop(self):
        self.workshop_page.click()

    def navigate_blog(self, blog_title):
        self.blog_page.click()
        expect(self.blog_page_title).to_have_text(blog_title)

    def navigate_contact_page(self, contact_title):
        self.contact_page.click()
        expect(self.page_title).to_have_text(contact_title)

