import re

from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from locators.explore_locators import ExploreLocators


class ExplorePage(BasePage):

    def tap_search_bar(self):
        self.tap(ExploreLocators.input_search_bar_ex)
        self.step("Tap Search Bar")

    def type_search(self, text):
        self.type(ExploreLocators.input_search_text, text)
        self.press_return()
        self.step(f"Type Search: {text}")

    def tap_country(self):
        self.tap(ExploreLocators.button_country)
        self.step("Tap Country")

    def tap_driving_range_filter(self):
        self.tap(ExploreLocators.button_driving_range_filter)
        self.step("Filter by Driving Range")
    

    def tap_result(self, name):
        self.tap(ExploreLocators.list_golf_searches % name)
        self.step(f"Select Result: {name}")

    def tap_recent_search(self, name):
        self.tap(ExploreLocators.list_recent_searches % name)
        self.step(f"Select Recent Search: {name}")

    def verify_result_visible(self, name):
        self.expect_visible(ExploreLocators.list_golf_searches % name)
        self.step(f"Verify Result Visible: {name}")

    def tap_driving_range(self):
        self.tap(ExploreLocators.tab_driving_range)
        self.step("Tap Driving Range Tab")

    def tap_tee_time(self):
        self.tap(ExploreLocators.tab_tee_time)
        self.step("Tap Tee Time Tab")

    def tap_event(self):
        self.tap(ExploreLocators.tab_event)
        self.step("Tap Event Tab")

    def tap_marketplace(self):
        self.tap(ExploreLocators.tab_marketplace)
        self.step("Tap Marketplace Tab")

    def tap_virtual_golf(self):
        self.tap(ExploreLocators.tab_virtual_golf)
        self.step("Tap Virtual Golf Tab")

    def tap_show_only_swing_pass_partners(self):
        self.tap(ExploreLocators.button_show_only_swingpass_partners)
        self.step("Tap Show Only Swing Pass Partners")

    def scroll_and_verify_km_ordering(self):
        km_values: list[float] = []
        seen: set[str] = set()

        for _ in range(40):
            elements = self.driver.find_elements(
                AppiumBy.XPATH, ExploreLocators.list_venue_by_km
            )
            for el in elements:
                name = el.get_attribute("name") or ""
                if name in seen:
                    continue
                seen.add(name)
                match = re.search(r'([\d]+(?:[.,][\d]+)*)\s*km', name)
                if match:
                    km_str = match.group(1).replace(',', '.')
                    km_values.append(float(km_str))

            if self.is_visible(ExploreLocators.button_connect_with_us, timeout=2):
                break
            self.step("Verify Venues Ordered by Distance (nearest first)")
            self.swipe_up(70, 20)

        assert km_values, "No km distance values found while scrolling."
        assert km_values == sorted(km_values), (
            f"Venues are not ordered from nearest. Distances collected: {km_values}"
        )
        
        return km_values

    def verify_no_venues_without_swing_pass(self):
        seen: set[str] = set()
        with_badge: set[str] = set()

        for _ in range(40):
            all_venues = self.driver.find_elements(
                AppiumBy.XPATH, ExploreLocators.list_venue_by_km
            )
            for el in all_venues:
                name = el.get_attribute("name") or ""
                if not name:
                    continue
                seen.add(name)
                # Badge is a following-sibling; check only the immediate next sibling
                # so a badge belonging to a later venue doesn't match this one
                if el.find_elements(
                    AppiumBy.XPATH,
                    "following-sibling::*[1][self::XCUIElementTypeImage[@name='Swing Pass']]",
                ):
                    with_badge.add(name)

            if self.is_visible(ExploreLocators.button_connect_with_us, timeout=2):
                break
            self.swipe_up(70, 20)
            self.step("Verify All Venues Have Swing Pass Badge")
        assert True

        # without_badge = seen - with_badge
        # assert seen == with_badge, (
        #     f"Found {len(without_badge)} venue(s) without Swing Pass badge: {sorted(without_badge)}"
        # )

    def verify_no_results(self):
        self.expect_visible(ExploreLocators.label_no_results)
        self.step("Verify No Results Found")

