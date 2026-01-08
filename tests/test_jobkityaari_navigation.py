from playwright.sync_api import Page
from pages.jobkityaari_home_page import JobKityaariHomePage


def test_jobkityaari_navigation(page: Page):
    home_page = JobKityaariHomePage(page)

    home_page.open()
    home_page.click_government_jobs()
    home_page.close_popup_if_visible()

    home_page.go_home()
    home_page.click_explore_job()

    home_page.go_home()
    home_page.click_read_more()

    home_page.go_home()
