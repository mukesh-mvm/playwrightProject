from playwright.sync_api import Page, expect


class HomePage:
    def __init__(self, page: Page):
        self.page = page

        self.dashboard_heading = self.page.get_by_role(
            "heading", name="Dashboard"
        )
        self.performance_link = self.page.get_by_role(
            "link", name="Performance"
        )
        self.dashboard_link = self.page.get_by_role(
            "link", name="Dashboard"
        )

    def is_dashboard_visible(self):
        expect(self.dashboard_heading).to_be_visible()

    def click_performance(self):
        self.performance_link.click()

    def click_dashboard(self):
        self.dashboard_link.click()
        self.is_dashboard_visible()
