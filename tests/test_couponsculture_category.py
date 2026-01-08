from playwright.sync_api import Page
from pages.couponsculture_login_page import CouponsCultureLoginPage
from pages.couponsculture_category_page import CouponsCultureCategoryPage


def test_update_category_status(page: Page):
    login_page = CouponsCultureLoginPage(page)
    category_page = CouponsCultureCategoryPage(page)

    login_page.open()
    login_page.login("devansh4@gmail.com", "123456")

    category_page.open_categories()
    category_page.toggle_fashion_category_status()
    category_page.update_category()
