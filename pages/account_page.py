from pages.base_page import BasePage
from locators.account_locators import AccountLocators


class AccountPage(BasePage):

    # ── Verify ─────────────────────────────────────────────────────────────────

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(AccountLocators.button_edit_my_personal_information, timeout)
        self.step("Verify Account Page Loaded")

    # def verify_profile_name(self, name):
    #     self.expect_visible(AccountLocators.label_profile_name % name)
    #     self.step(f"Verify Profile Name: {name}")

    # def verify_profile_phone(self, phone):
    #     self.expect_visible(AccountLocators.label_profile_phone % phone)
    #     self.step(f"Verify Profile Phone: {phone}")

    def verify_swing_credits_balance(self, amount):
        self.expect_visible(AccountLocators.label_swing_credits_balance % amount)
        self.step(f"Verify Swing Credits Balance: {amount}")

    def verify_menu_items_visible(self):
        self.expect_visible(AccountLocators.button_edit_my_personal_information)
        self.expect_visible(AccountLocators.button_saved_credit_cards)
        self.expect_visible(AccountLocators.button_notifications_settings)
        self.expect_visible(AccountLocators.button_my_receipts)
        self.expect_visible(AccountLocators.button_log_out)
        self.step("Verify Account Menu Items Visible")

    # ── Navigation ─────────────────────────────────────────────────────────────

    def tap_edit_my_personal_information(self):
        self.tap(AccountLocators.button_edit_my_personal_information)
        self.step("Tap Edit My Personal Information")

    def tap_saved_credit_cards(self):
        self.tap(AccountLocators.button_saved_credit_cards)
        self.step("Tap Saved Credit Cards")

    def tap_notification_settings(self):
        self.tap(AccountLocators.button_notifications_settings)
        self.step("Tap Notification Settings")

    def tap_my_receipts(self):
        self.tap(AccountLocators.button_my_receipts)
        self.step("Tap My Receipts")

    def tap_give_us_feedback(self):
        self.tap(AccountLocators.button_give_us_feedback)
        self.step("Tap Give Us Feedback")

    def tap_contact_swing_support(self):
        self.tap(AccountLocators.button_contact_swing_support)
        self.step("Tap Contact Swing Support")

    def tap_delete_my_account(self):
        self.tap(AccountLocators.button_delete_my_account)
        self.step("Tap Delete My Account")

    def tap_terms_and_conditions(self):
        self.tap(AccountLocators.button_terms_condition)
        self.step("Tap Terms & Conditions")

    def tap_privacy_policy(self):
        self.tap(AccountLocators.button_privacy_policy)
        self.step("Tap Privacy Policy")

    def tap_log_out(self):
        self.tap(AccountLocators.button_log_out)
        self.step("Tap Log Out")
