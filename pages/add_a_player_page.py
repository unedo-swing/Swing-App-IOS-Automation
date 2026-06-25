import time
from pages.base_page import BasePage
from locators.add_a_player_locators import AddAPlayerLocators


class AddAPlayerPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(AddAPlayerLocators.title_add_a_player, timeout)
        self.step("Verify Add a Player Page Loaded")

    def tap_close(self):
        self.tap(AddAPlayerLocators.button_close_add_player)
        self.step("Tap Close Add Player")

    def tap_search_a_friend(self):
        self.tap(AddAPlayerLocators.button_search_a_friend)
        self.step("Tap Search a Friend")

    def tap_add_manually(self):
        self.tap(AddAPlayerLocators.button_add_manually)
        self.step("Tap Add Manually")

    def search_player(self, name):
        self.type(AddAPlayerLocators.input_search_bar_player_name, name)
        self.step(f"Search Player: {name}")

    def select_player(self, name):
        self.tap(AddAPlayerLocators.list_player_name % name)
        self.step(f"Select Player: {name}")

    def enter_firstname(self, name):
        self.type(AddAPlayerLocators.input_firstname, name)
        self.step(f"Enter First Name: {name}")

    def enter_lastname(self, name):
        self.type(AddAPlayerLocators.input_lastname, name)
        self.step(f"Enter Last Name: {name}")

    def enter_phone(self, number):
        self.type(AddAPlayerLocators.input_phone_number, number)
        self.step(f"Enter Phone: {number}")

    def enter_email(self, email):
        self.type(AddAPlayerLocators.input_email, email)
        time.sleep(2)
        self.press_done()
        self.step(f"Enter Email: {email}")

    def tap_save(self):
        self.tap(AddAPlayerLocators.button_save_player)
        self.step("Tap Save Player")
    
    def add_player_swing(self, player_name):
        self.tap_search_a_friend()
        self.search_player(player_name)
        self.select_player(player_name)
    
    def tap_country_code(self):
        self.tap(AddAPlayerLocators.button_dropdown_country_code)
        self.step("Tap Country Code Dropdown")

    def enter_country_name(self, country_name):
        self.type(AddAPlayerLocators.input_country_code, country_name)
        self.step(f"Search Country: {country_name}")

    def select_label_country_name(self, country_name):
        self.tap(AddAPlayerLocators.label_country_code % country_name)
        self.step(f"Select Country: {country_name}")

    def select_country_code(self, country_name):
        self.tap_country_code()
        self.enter_country_name(country_name)
        self.select_label_country_name(country_name)

    def verify_validation_error_visible(self):
        visible = (
            self.is_visible(AddAPlayerLocators.label_validation_error_firstname)
            or self.is_visible(AddAPlayerLocators.label_validation_error_lastname)
            or self.is_visible(AddAPlayerLocators.label_validation_error_phone)
        )
        assert visible, "Expected at least one validation error message to be displayed"
        self.step("Verify Validation Error Visible")

    def add_manual_player(self, first_name, last_name, country_name, phone_number, email):
        self.tap_add_manually()
        self.enter_firstname(first_name)
        self.enter_lastname(last_name)
        self.select_country_code(country_name)
        self.enter_phone(phone_number)
        if email:
            self.enter_email(email)
        else:
            self.hide_keyboard()
        self.tap_save()
