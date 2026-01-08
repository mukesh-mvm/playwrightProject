from playwright.sync_api import Page, expect


class SuperNProHomePage:
    URL = "https://supernpro.com/"

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.close_popup_button = self.page.get_by_role("button", name="✕")
        self.first_feature_link = self.page.get_by_role(
            "link", name="A Simple Phone, A Timeless"
        )
        self.railway_alert_link = self.page.get_by_role(
            "link",
            name=(
                "Railway Passengers Alert: Reservation Chart to Be Released "
                "10 Hours Prior to Departure Railway Passengers Alert: "
                "Reservation Chart to Be Released 10 Hours Prior to Departure"
            ),
            exact=True,
        )
        self.whatsapp_security_link = self.page.get_by_role(
            "link",
            name=(
                "8 Essential WhatsApp Security Features You Should Turn On Now "
                "8 Essential WhatsApp Security Features You Should Turn On Now "
                "Hackers are targeting WhatsApp users with new scams. "
                "Learn about 8 powerful privacy and security features that "
                "help protect your data and messages."
            ),
            exact=True,
        )

    def open(self):
        self.page.goto(self.URL)
        expect(self.page).to_have_url(self.URL)

    def close_popup_if_visible(self):
        if self.close_popup_button.is_visible():
            self.close_popup_button.click()

    def click_first_feature(self):
        self.first_feature_link.first.click()

    def open_railway_alert_article(self):
        self.railway_alert_link.click()

    def open_whatsapp_security_article(self):
        self.whatsapp_security_link.click()
