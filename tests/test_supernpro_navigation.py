from playwright.sync_api import Page
from pages.supernpro_home_page import SuperNProHomePage


def test_supernpro_article_navigation(page: Page):
    home_page = SuperNProHomePage(page)

    home_page.open()
    home_page.close_popup_if_visible()

    home_page.click_first_feature()
    home_page.open_railway_alert_article()
    home_page.open_whatsapp_security_article()
