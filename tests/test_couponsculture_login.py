from playwright.sync_api import Page
from pages.couponsculture_login_page import CouponsCultureLoginPage


def test_couponsculture_login_logout(page: Page):
    login_page = CouponsCultureLoginPage(page)

    login_page.open()
    login_page.login("devansh4@gmail.com", "123456")
    login_page.logout()
