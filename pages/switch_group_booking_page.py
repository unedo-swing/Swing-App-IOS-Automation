from pages.base_page import BasePage
from locators.switch_group_booking_locators import SwitchGroupBookingLocators


class SwitchGroupBookingPage(BasePage):

    def tap_switch_to_group(self):
        self.tap(SwitchGroupBookingLocators.button_switch_to_group_booking)

    def tap_learn_more(self):
        self.tap(SwitchGroupBookingLocators.button_learn_more_about_booking_methods)

    def tap_close(self):
        if(self.is_present(SwitchGroupBookingLocators.button_close_dialog)):
            self.tap(SwitchGroupBookingLocators.button_close_dialog)
        else:
            print("Nothing comes")
        
