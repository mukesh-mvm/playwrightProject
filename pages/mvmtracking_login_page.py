from playwright.sync_api import Page, expect


class MVMTrackingLoginPage:
    def __init__(self, page: Page):
        self.page = page

        # Define locators
        self.username_input = self.page.locator("input[name*='email'], input[type='text']")
        self.password_input = self.page.locator("input[type='password']")
        self.login_button = self.page.get_by_role("button", name="Sign In").first

    def goto(self):
        self.page.goto("https://mvmtracking.com/")   # main login page :contentReference[oaicite:1]{index=1}

    def is_login_form_visible(self):
        expect(self.username_input).to_be_visible()
        expect(self.password_input).to_be_visible()
        expect(self.login_button).to_be_visible()

    def enter_credentials(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)

    def click_login(self):
        self.login_button.click()
