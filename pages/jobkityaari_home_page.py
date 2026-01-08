from playwright.sync_api import Page, expect


class JobKityaariHomePage:
    URL = "https://jobkityaari.com/"

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.govt_jobs_link = self.page.get_by_role(
            "link", name="Government Jobs"
        )
        self.close_popup_button = self.page.get_by_role(
            "button", name="✕"
        )
        self.home_link = self.page.get_by_role(
            "link", name="JobKityaari Home"
        )
        self.explore_job_button = self.page.get_by_role(
            "button", name="Explore Job"
        )
        self.read_more_button = self.page.get_by_role(
            "button", name="Read More"
        )

    def open(self):
        self.page.goto(self.URL)
        expect(self.page).to_have_url(self.URL)

    def click_government_jobs(self):
        self.govt_jobs_link.first.click()

    def close_popup_if_visible(self):
        if self.close_popup_button.is_visible():
            self.close_popup_button.click()

    def go_home(self):
        self.home_link.click()

    def click_explore_job(self):
        self.explore_job_button.first.click()

    def click_read_more(self):
        self.read_more_button.first.click()
