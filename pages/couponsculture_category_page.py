from playwright.sync_api import Page, expect


class CouponsCultureCategoryPage:
    def __init__(self, page: Page):
        self.page = page

        # Navigation
        self.categories_menu = self.page.get_by_text("Categories")

        # Category row (Fashion)
        self.fashion_category_row = self.page.get_by_role(
            "row", name="Fashion Active Inactive"
        )

        self.status_toggle = self.fashion_category_row.get_by_role("switch")
        self.update_button = self.page.get_by_role("button", name="Update").first
        self.edit_modal_update_button = (
            self.page.get_by_label("Edit Category")
            .get_by_role("button", name="Update")
        )

    def open_categories(self):
        self.categories_menu.click()
        expect(self.page).to_have_url(lambda url: "category" in url)

    def toggle_fashion_category_status(self):
        self.status_toggle.click()
        self.status_toggle.click()

    def update_category(self):
        self.update_button.click()
        self.edit_modal_update_button.click()
