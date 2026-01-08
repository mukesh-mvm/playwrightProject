from playwright.sync_api import Page, expect


class CouponsCultureLoginPage:
    URL = "https://admin.couponsculture.com/"

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.email_input = self.page.get_by_role("textbox", name="Email")
        self.password_input = self.page.get_by_role("textbox", name="Password")
        self.login_button = self.page.get_by_role("button", name="Login")
        self.logout_button = self.page.get_by_role("button", name="Logout")

    def open(self):
        self.page.goto(self.URL)
        expect(self.page).to_have_url(self.URL)

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def logout(self):
        self.logout_button.click()
