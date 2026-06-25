from pages.base_page import BasePage
from locators.select_country_locators import SelectCountryLocators


class SelectCountryPage(BasePage):

    def select_indonesia(self):
        self.tap(SelectCountryLocators.button_country_indonesia)
        self.step("Select Country - Indonesia")

    def select_malaysia(self):
        self.tap(SelectCountryLocators.button_country_malaysia)
        self.step("Select Country - Malaysia")
    
    def select_country(self, country_name):
        if country_name == "Indonesia":
            self.select_indonesia()
        else:
            self.select_malaysia()
