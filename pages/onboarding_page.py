from pages.base_page import BasePage
from locators.onboarding_locators import OnboardingLocators


class OnboardingPage(BasePage):

    # ── Verify ─────────────────────────────────────────────────────────────────

    def verify_page_loaded(self, timeout=15):
        self.assert_copy("TITLE_ONBOARDING")
        self.step("Verify Onboarding Page Loaded")

    def verify_next_button_disabled(self):
        self.expect_not_tappable(OnboardingLocators.button_next)
        self.step("Verify Next Button Is Disabled")

    # ── Personal info ──────────────────────────────────────────────────────────

    def enter_first_name(self, name):
        self.type(OnboardingLocators.input_first_name, name)
        self.step(f"Enter First Name: {name}")

    def enter_last_name(self, name):
        self.type(OnboardingLocators.input_last_name, name)
        self.step(f"Enter Last Name: {name}")

    def enter_username(self, username):
        self.type(OnboardingLocators.input_username, username)
        self.step(f"Enter Username: {username}")

    def enter_email(self, email):
        self.type(OnboardingLocators.input_email, email)
        self.hide_keyboard()
        self.step(f"Enter Email: {email}")

    # ── Birthday ───────────────────────────────────────────────────────────────

    def tap_birthday(self):
        self.tap(OnboardingLocators.button_birthday)
        self.step("Tap Birthday")

    def select_month(self, month):
        self.scroll_picker_to_value(
            OnboardingLocators.scroll_view_month, str(month),
            tap_xpath=OnboardingLocators.button_month_birthday % month,
        )
        self.step(f"Select Month: {month}")

    def select_day(self, day):
        self.scroll_picker_to_value(
            OnboardingLocators.scroll_view_day, str(day),
            tap_xpath=OnboardingLocators.button_day_birthday % day,
        )
        self.step(f"Select Day: {day}")

    def select_year(self, year):
        self.scroll_picker_to_value(
            OnboardingLocators.scroll_view_year, str(year),
            tap_xpath=OnboardingLocators.button_year_birthday % year,
        )
        self.step(f"Select Year: {year}")

    def confirm_birthday(self):
        self.tap(OnboardingLocators.button_confirm_select_birthday)
        self.step("Confirm Birthday")

    def close_birthday_picker(self):
        self.tap(OnboardingLocators.button_x_select_birthday)
        self.step("Close Birthday Picker")

    def select_birthday(self, date):
        list_date = date.split(" ")
        self.tap_birthday()
        self.select_month(list_date[1])
        self.select_day(list_date[0])
        self.select_year(list_date[2])
        self.confirm_birthday()

    # ── Nationality ────────────────────────────────────────────────────────────

    def tap_nationality(self):
        self.tap(OnboardingLocators.button_nationality)
        self.step("Tap Nationality")

    def search_nationality(self, country):
        self.type(OnboardingLocators.input_search_bar_nationality, country)
        self.step(f"Search Nationality: {country}")

    def select_nationality(self, country):
        self.tap(OnboardingLocators.label_country_code % country)
        self.step(f"Select Nationality: {country}")

    def set_nationality(self, country):
        self.tap_nationality()
        self.search_nationality(country)
        self.select_nationality(country)

    # ── Gender ─────────────────────────────────────────────────────────────────

    def tap_gender(self):
        self.tap(OnboardingLocators.button_gender)
        self.step("Tap Gender")

    def select_gender(self, gender):
        self.tap(OnboardingLocators.list_gender % gender)
        self.step(f"Select Gender: {gender}")

    def set_gender(self, gender):
        self.tap_gender()
        self.select_gender(gender)

    # ── Submit ─────────────────────────────────────────────────────────────────

    def tap_next(self):
        self.tap(OnboardingLocators.button_next)
        self.step("Tap Next")

    def tap_previous(self):
        self.tap(OnboardingLocators.button_previous)
        self.step("Tap Previous")

    def tap_finish(self):
        self.tap(OnboardingLocators.button_finish)
        self.step("Tap Finish")

    # ── How did you hear about us ──────────────────────────────────────────────

    def tap_social_media(self):
        self.tap(OnboardingLocators.social_media)
        self.step("Tap Social Media")

    def tap_article_or_blogs(self):
        self.tap(OnboardingLocators.article_or_blogs)
        self.step("Tap Article or Blogs")

    def tap_recommended_by_friends_or_family(self):
        self.tap(OnboardingLocators.recommended_by_friends_or_family)
        self.step("Tap Recommended by Friends or Family")

    def tap_web_search(self):
        self.tap(OnboardingLocators.web_search)
        self.step("Tap Web Search")

    def tap_offline_advertisement(self):
        self.tap(OnboardingLocators.offline_advertisement)
        self.step("Tap Offline Advertisement")

    def tap_a_swing_event(self):
        self.tap(OnboardingLocators.a_swing_event)
        self.step("Tap A Swing Event")

    def tap_others(self):
        self.tap(OnboardingLocators.others)
        self.step("Tap Others")

    def select_heard_about_us(self, source: str):
        """Tap the matching 'How did you hear about us' option by source name."""
        options = {
            "Social media":                      self.tap_social_media,
            "Article or blogs":                  self.tap_article_or_blogs,
            "Recommended by friends or family":  self.tap_recommended_by_friends_or_family,
            "Web search":                        self.tap_web_search,
            "Offline advertisement":             self.tap_offline_advertisement,
            "A Swing event":                     self.tap_a_swing_event,
            "Others":                            self.tap_others,
        }
        action = options.get(source)
        assert action, f"Unknown source: '{source}'. Valid options: {list(options)}"
        action()
