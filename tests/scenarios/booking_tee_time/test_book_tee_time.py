from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.home_page import HomePage
from pages.explore_page import ExplorePage
from pages.golf_course_details_page import GolfCourseDetailsPage
from pages.booking_methods_page import BookingMethodsPage
from pages.booking_confirmation_page import BookingConfirmationPage
from pages.available_promos_page import AvailablePromosPage
from pages.add_a_player_page import AddAPlayerPage
from pages.select_payment_method_page import SelectPaymentMethodPage
from pages.switch_group_booking_page import SwitchGroupBookingPage
from pages.confirmed_booking_page import ConfirmedBookingPage
from pages.activity_page import ActivityPage
from pages.booking_details_page import BookingDetailsPage

import pytest

SHEET = "TeeTime"


class TestBookTeeTime:

    _STATUS_MAP = {
        "Swing pass member": "swing_pass_member",
        "Regular member":    "regular_member",
        "Manually added" : "manually added"
    }

    # ── Shared helpers ─────────────────────────────────────────────────────────

    def _navigate_to_booking_confirmation(
        self, home_page, explore_page, golf_course_details_page,
        booking_methods_page, data,
    ):
        golf_course = data.get("GOLF_COURSE")
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course)
        explore_page.verify_result_visible(golf_course)
        explore_page.tap_result(golf_course)
        golf_course_details_page.verify_page_loaded()
        golf_course_details_page.select_date_from_calender(golf_course, data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_standard_booking()

    def _add_swing_players(
        self, data, booking_confirmation_page, add_a_player_page, switch_group_booking_page,
    ):
        for i in range(1, 4):
            player_name = data.get(f"PLAYER_NAME_{i}")
            if not player_name:
                continue
            booking_confirmation_page.tap_add_player()
            add_a_player_page.add_player_swing(player_name)
            switch_group_booking_page.tap_close()
            status = data.get(f"PLAYER_STATUS_{i}", "Swing pass member")
            booking_confirmation_page.verify_player_name(
                player_name, self._STATUS_MAP.get(status, "swing_pass_member")
            )

    def _add_manual_players(self, data, booking_confirmation_page, add_a_player_page):
        for i in range(1, 4):
            first_name = data.get(f"MANUAL_PLAYER_FIRST_NAME_{i}")
            if not first_name:
                continue
            booking_confirmation_page.tap_add_player()
            add_a_player_page.add_manual_player(
                first_name=first_name,
                last_name=data.get(f"MANUAL_PLAYER_LAST_NAME_{i}"),
                country_name=data.get(f"MANUAL_PLAYER_COUNTRY_NAME_{i}"),
                phone_number=data.get(f"MANUAL_PLAYER_PHONE_NUMBER_{i}"),
                email=data.get(f"MANUAL_PLAYER_EMAIL_{i}", ""),
            )
            booking_confirmation_page.verify_player_name(first_name, "manually_added")

    def _apply_promo(
        self, player_name, promo_name, promo_code,
        booking_confirmation_page, available_promos_page,
    ):
        if promo_name:
            booking_confirmation_page.tap_change_promo(player_name)
            available_promos_page.apply_promo(promo_name)
        elif promo_code:
            booking_confirmation_page.tap_change_promo(player_name)
            available_promos_page.tap_add_promo_code()
            available_promos_page.enter_promo_code(promo_code)
            available_promos_page.tap_submit_promo()
            
    def _remove_promo(
        self, player_name, booking_confirmation_page, available_promos_page,
    ):
        no_promo = booking_confirmation_page.verify_no_promo(player_name)
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(player_name)
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()

    def _verify_and_apply_promo(
        self, player_name, status, promo_name, promo_code,
        booking_confirmation_page, available_promos_page,
    ):
        booking_confirmation_page.verify_player_name(player_name, status)
        if promo_name:
            current_promo = booking_confirmation_page.get_promo_name(player_name)
            if current_promo == promo_name:
                booking_confirmation_page.verify_promo_name(player_name, promo_name)
            else:
                booking_confirmation_page.tap_change_promo(player_name)
                available_promos_page.search_and_apply_promo(promo_name)
        elif promo_code:
            booking_confirmation_page.tap_change_promo(player_name)
            available_promos_page.apply_promo_by_code(promo_code)


    def _complete_booking(
        self, data, booking_confirmation_page,
        select_payment_method_page, confirmed_booking_page,
    ):
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)
        booking_number = confirmed_booking_page.get_booking_code()
        confirmed_booking_page.tap_finish()
        return booking_number

    def _verify_activity_and_details(
        self, data, home_page, activity_page, booking_details_page, booking_number,
    ):
        time_start = data.get("TIME_SLOT", "").split(" - ")[0]
        home_page.tap_activity()
        activity_page.verify_page_loaded()
        activity_page.tap_tee_time_tab()
        activity_page.verify_booking_card(data.get("GOLF_COURSE"), data.get("DATE"), time_start, "Upcoming")
        activity_page.tap_booking_card(data.get("GOLF_COURSE"), data.get("DATE"), time_start, "Upcoming")
        booking_details_page.verify_page_loaded()
        booking_details_page.verify_booking_number(booking_number)

    # ── TC_00001: host only ────────────────────────────────────────────────────

    @pytest.mark.skip
    def test_book_standard_tee_time_without_promo(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00002: 1 swing player ───────────────────────────────────────────────

    @pytest.mark.skip
    def test_book_standard_without_promo_1_swing(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_1"),
            data.get("PLAYER_NAME_STATUS_1"),
        )
        self._remove_promo(data.get("PLAYER_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00003: 2 swing players ──────────────────────────────────────────────

    @pytest.mark.skip
    def test_book_standard_without_promo_2_swing(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_1"),
            data.get("PLAYER_NAME_STATUS_1"),
        )
        self._remove_promo(data.get("PLAYER_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_2"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_2"),
            data.get("PLAYER_NAME_STATUS_2"),
        )
        self._remove_promo(data.get("PLAYER_NAME_2"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00004: 3 swing players ──────────────────────────────────────────────
    @pytest.mark.skip
    def test_book_standard_without_promo_3_swing(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00004")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_1"),
            data.get("PLAYER_NAME_STATUS_1"),
        )
        self._remove_promo(data.get("PLAYER_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_2"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_2"),
            data.get("PLAYER_NAME_STATUS_2"),
        )
        self._remove_promo(data.get("PLAYER_NAME_2"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_3"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_3"),
            data.get("PLAYER_NAME_STATUS_3"),
        )
        self._remove_promo(data.get("PLAYER_NAME_3"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00005: 1 manual player ──────────────────────────────────────────────
    @pytest.mark.skip
    def test_book_standard_without_promo_1_manual(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00005")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_1"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00006: 2 manual players ─────────────────────────────────────────────
    @pytest.mark.skip
    def test_book_standard_without_promo_2_manual(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00006")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_1"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_2"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_2"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_2"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_2"),
            email=data.get("MANUAL_PLAYER_EMAIL_2", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_2"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_2"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00007: 3 manual players ─────────────────────────────────────────────

    def test_book_standard_without_promo_3_manual(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00007")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_1"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_2"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_2"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_2"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_2"),
            email=data.get("MANUAL_PLAYER_EMAIL_2", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_2"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_2"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_3"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_3"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_3"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_3"),
            email=data.get("MANUAL_PLAYER_EMAIL_3", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_3"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_3"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00008: 1 swing + 1 manual ──────────────────────────────────────────

    def test_book_standard_without_promo_1_swing_1_manual(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00008")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_1"),
            data.get("PLAYER_NAME_STATUS_1"),
        )
        self._remove_promo(data.get("PLAYER_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_1"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00009: 1 swing + 2 manual ──────────────────────────────────────────

    def test_book_standard_without_promo_1_swing_2_manual(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00009")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_1"),
            data.get("PLAYER_NAME_STATUS_1"),
        )
        self._remove_promo(data.get("PLAYER_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_1"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_2"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_2"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_2"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_2"),
            email=data.get("MANUAL_PLAYER_EMAIL_2", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_2"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_2"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00010: 2 swing + 1 manual ──────────────────────────────────────────

    def test_book_standard_without_promo_2_swing_1_manual(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00010")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        booking_confirmation_page.verify_player_name(host_name, data.get("PLAYER_NAME_HOST_STATUS"))
        self._remove_promo(host_name, booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_1"),
            data.get("PLAYER_NAME_STATUS_1"),
        )
        self._remove_promo(data.get("PLAYER_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_2"))
        switch_group_booking_page.tap_close()
        booking_confirmation_page.verify_player_name(
            data.get("PLAYER_NAME_2"),
            data.get("PLAYER_NAME_STATUS_2"),
        )
        self._remove_promo(data.get("PLAYER_NAME_2"), booking_confirmation_page, available_promos_page)

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1", ""),
        )
        booking_confirmation_page.verify_player_name(data.get("MANUAL_PLAYER_FIRST_NAME_1"), "manually_added")
        self._remove_promo(data.get("MANUAL_PLAYER_FIRST_NAME_1"), booking_confirmation_page, available_promos_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── Promo verification helpers ─────────────────────────────────────────────

    def _verify_player_with_promo(self, player_name, status, promo_name, booking_confirmation_page):
        booking_confirmation_page.verify_player_name(player_name, status)
        if promo_name:
            booking_confirmation_page.verify_promo_name(player_name, promo_name)

    def _verify_all_players_with_promo(self, data, host_name, booking_confirmation_page):
        self._verify_player_with_promo(
            host_name,
            self._STATUS_MAP.get(data.get("PLAYER_NAME_HOST_STATUS"), "swing_pass_member"),
            data.get("HOST_PROMO_NAME"),
            booking_confirmation_page,
        )
        for i in range(1, 4):
            player_name = data.get(f"PLAYER_NAME_{i}")
            if not player_name:
                continue
            self._verify_player_with_promo(
                player_name,
                self._STATUS_MAP.get(data.get(f"PLAYER_STATUS_{i}"), "swing_pass_member"),
                data.get(f"PLAYER_PROMO_NAME_{i}"),
                booking_confirmation_page,
            )
        for i in range(1, 4):
            first_name = data.get(f"MANUAL_PLAYER_FIRST_NAME_{i}")
            if not first_name:
                continue
            self._verify_player_with_promo(
                first_name,
                "manually_added",
                data.get(f"MANUAL_PLAYER_PROMO_NAME_{i}"),
                booking_confirmation_page,
            )

    # ── TC_00011: host only + promo verification ───────────────────────────────

    @pytest.mark.skip
    def test_book_standard_host_only_verify_promo(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00011")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )
        self._verify_all_players_with_promo(data, host_name, booking_confirmation_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_00012: host + 1 swing player + promo verification ──────────────────

    @pytest.mark.skip
    def test_book_standard_1_swing_verify_promo(
        self, pdf_report: PDFReportHelper,
        home_page: HomePage, explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
        booking_details_page: BookingDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00012")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        host_name = data.get("PLAYER_NAME_HOST", "")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.verify_booking_details_confirmation_tee_time(
            data.get("GOLF_COURSE"), data.get("DATE"), data.get("SESSION"), data.get("TIME_SLOT")
        )

        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_player_swing(data.get("PLAYER_NAME_1"))
        switch_group_booking_page.tap_close()

        self._verify_all_players_with_promo(data, host_name, booking_confirmation_page)

        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)
