from playwright.sync_api import Page
from pages.mvmtracking_login_page import MVMTrackingLoginPage


def test_mvmtracking_login_ui(page: Page):
    login_page = MVMTrackingLoginPage(page)

    # Navigate to site
    login_page.goto()

    # Check that the login form displays
    login_page.is_login_form_visible()

    # Enter example credentials
    login_page.enter_credentials("mukesh@gmail.com", "Mukesh@123")

    # Click login (won’t succeed without real credentials)
    login_page.click_login()
