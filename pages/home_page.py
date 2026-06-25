from pages.base_page import BasePage, TIMEOUT
from locators.home_locators import HomeLocators


class HomePage(BasePage):

    def wait_until_loaded(self, timeout=15):
        self.wait_visible(HomeLocators.label_how_would_you_like, timeout)

    # ── Bottom Nav ─────────────────────────────────────────────────────────────

    def tap_home(self):
        self.tap(HomeLocators.menu_home)
        self.step("Tap Home")

    def tap_activity(self):
        self.tap(HomeLocators.menu_activity)
        self.step("Tap Activity")

    def tap_account(self):
        self.tap(HomeLocators.menu_account)
        self.step("Tap Account")

    # ── Header ─────────────────────────────────────────────────────────────────

    def tap_search_bar(self):
        self.tap(HomeLocators.input_search_bar)
        self.step("Tap Search Bar")

    def tap_country_button(self):
        self.tap(HomeLocators.button_country)
        self.step("Tap Country Button")

    def tap_notification(self):
        self.tap(HomeLocators.button_notification)
        self.step("Tap Notification")

    def tap_sport_type(self):
        self.tap(HomeLocators.button_sport_type)
        self.step("Tap Sport Type")

    # ── Main Menu ──────────────────────────────────────────────────────────────

    def tap_swing_pass(self):
        self.tap(HomeLocators.button_swing_pass)
        self.step("Tap Swing Pass")

    def tap_swing_credit(self):
        self.tap(HomeLocators.button_swing_credit)
        self.step("Tap Swing Credit")

    def tap_book_tee_time(self):
        self.tap(HomeLocators.menu_book_tee_time)
        self.step("Tap Book Tee Time")

    def tap_book_driving_range(self):
        self.tap(HomeLocators.menu_book_driving_range)
        self.step("Tap Book Driving Range")

    def tap_register_events(self):
        self.tap(HomeLocators.menu_register_events)
        self.step("Tap Register Events")

    def tap_buy_sell_marketplace(self):
        self.tap(HomeLocators.menu_buy_sell_marketplace)
        self.step("Tap Buy/Sell Marketplace")

    # ── Verify ─────────────────────────────────────────────────────────────────

    def verify_loaded(self, timeout=TIMEOUT):
        self.expect_visible(HomeLocators.input_search_bar, timeout)
        self.expect_visible(HomeLocators.menu_home, timeout)
        self.step("Verify Home Page Loaded")
    
    def verify_page_turn_on_notification(self):
        self.assert_copy("TITLE_TURN_ON_NOTIFICATION")
        self.assert_copy("LABEL_TURN_ON_NOTIFICATION")
        self.step("Verify Turn On Notification Page Loaded")
    
    def tap_yes_notify_me(self):
        self.tap(HomeLocators.button_yes_notify_me)
        self.step("Tap Yes, Notify Me")
    
    def tap_close_dialog_notify_me(self):
        self.tap(HomeLocators.button_close_turn_on_notification)
        self.step("Close Dialog Button Notify Me")
