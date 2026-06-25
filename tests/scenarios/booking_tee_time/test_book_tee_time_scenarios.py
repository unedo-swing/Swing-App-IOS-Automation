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

SHEET = "BookTeeTime"


class TestBookTeeTimeScenarios:

    # ── Shared navigation helpers ──────────────────────────────────────────────

    def _navigate_to_golf_course_detail(self, home_page, explore_page, golf_course_details_page, golf_course_name):
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.verify_result_visible(golf_course_name)
        explore_page.tap_result(golf_course_name)
        golf_course_details_page.verify_golf_course_name(golf_course_name)

    def _navigate_to_booking_confirmation(
        self, home_page, explore_page, golf_course_details_page,
        booking_methods_page, data
    ):
        golf_course_name = data.get("GOLF_COURSE")
        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_standard_booking()

    # ── TS-BTT-001 ─────────────────────────────────────────────────────────────

    def test_ts_btt_001_navigate_to_explore(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()

    # ── TS-BTT-002 ─────────────────────────────────────────────────────────────

    def test_ts_btt_002_search_golf_course_on_explore(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(data.get("GOLF_COURSE"))
        explore_page.verify_result_visible(data.get("GOLF_COURSE"))

    # ── TS-BTT-003 ─────────────────────────────────────────────────────────────

    def test_ts_btt_003_open_golf_course_detail(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, data.get("GOLF_COURSE"))
        golf_course_details_page.verify_page_loaded()

    # ── TS-BTT-004 ─────────────────────────────────────────────────────────────

    def test_ts_btt_004_verify_detail_page_components(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_004")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, golf_course_name)
        golf_course_details_page.verify_back_button_visible()
        golf_course_details_page.verify_share_button_visible()
        golf_course_details_page.verify_image_slideshow_visible()
        golf_course_details_page.verify_golf_course_name(golf_course_name)
        golf_course_details_page.verify_calendar_visible()
        golf_course_details_page.verify_sessions_visible()
        golf_course_details_page.verify_time_slots_visible()

    # ── TS-BTT-005 ─────────────────────────────────────────────────────────────

    def test_ts_btt_005_back_arrow_navigation(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_005")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, data.get("GOLF_COURSE"))
        golf_course_details_page.tap_back()
        explore_page.tap_search_bar()

    # ── TS-BTT-006 ─────────────────────────────────────────────────────────────

    def test_ts_btt_006_share_golf_course(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_006")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, data.get("GOLF_COURSE"))
        golf_course_details_page.tap_share()

    # ── TS-BTT-007 ─────────────────────────────────────────────────────────────

    def test_ts_btt_007_image_slideshow(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_007")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, data.get("GOLF_COURSE"))
        golf_course_details_page.verify_image_slideshow_visible()
        golf_course_details_page.swipe_image_slideshow()

    # ── TS-BTT-008 ─────────────────────────────────────────────────────────────

    def test_ts_btt_008_select_date_from_calendar(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_008")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.verify_sessions_visible()

    # ── TS-BTT-009 ─────────────────────────────────────────────────────────────

    def test_ts_btt_009_select_session_and_time_slot(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_009")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.verify_book_tee_time_button_enabled()

    # ── TS-BTT-010 ─────────────────────────────────────────────────────────────

    def test_ts_btt_010_booking_type_options_displayed(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_010")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.verify_options_displayed()

    # ── TS-BTT-011 ─────────────────────────────────────────────────────────────

    def test_ts_btt_011_select_standard_booking(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_011")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.verify_page_loaded()

    # ── TS-BTT-012 ─────────────────────────────────────────────────────────────

    def test_ts_btt_012_select_group_booking(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_012")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")

        self._navigate_to_golf_course_detail(home_page, explore_page, golf_course_details_page, golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_group_booking()

    # ── TS-BTT-013 ─────────────────────────────────────────────────────────────

    def test_ts_btt_013_host_adds_players_max_3(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
        switch_group_booking_page: SwitchGroupBookingPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_013")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )

        player_names = [
            v for k, v in sorted(data.items())
            if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
        ]

        for name in player_names:
            booking_confirmation_page.tap_add_player()
            add_a_player_page.tap_search_a_friend()
            add_a_player_page.search_player(name)
            add_a_player_page.select_player(name)
            switch_group_booking_page.tap_close()

        booking_confirmation_page.verify_add_player_button_not_visible()

    # ── TS-BTT-014 ─────────────────────────────────────────────────────────────

    def test_ts_btt_014_invite_player_via_swing(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
        switch_group_booking_page: SwitchGroupBookingPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_014")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        player_name = data.get("PLAYER_NAME_1")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.tap_add_player()
        add_a_player_page.tap_search_a_friend()
        add_a_player_page.search_player(player_name)
        add_a_player_page.select_player(player_name)
        switch_group_booking_page.tap_close()

    # ── TS-BTT-015 ─────────────────────────────────────────────────────────────

    def test_ts_btt_015_invite_player_manually_all_fields(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_015")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email=data.get("MANUAL_PLAYER_EMAIL_1"),
        )

    # ── TS-BTT-016 ─────────────────────────────────────────────────────────────

    def test_ts_btt_016_invite_player_manually_without_email(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_016")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.tap_add_player()
        add_a_player_page.add_manual_player(
            first_name=data.get("MANUAL_PLAYER_FIRST_NAME_1"),
            last_name=data.get("MANUAL_PLAYER_LAST_NAME_1"),
            country_name=data.get("MANUAL_PLAYER_COUNTRY_NAME_1"),
            phone_number=data.get("MANUAL_PLAYER_PHONE_NUMBER_1"),
            email="",
        )

    # ── TS-BTT-017 ─────────────────────────────────────────────────────────────

    def test_ts_btt_017_manual_invite_mandatory_field_validation(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_017")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.tap_add_player()
        add_a_player_page.tap_add_manually()
        add_a_player_page.tap_save()
        add_a_player_page.verify_validation_error_visible()

    # ── TS-BTT-018 ─────────────────────────────────────────────────────────────

    def test_ts_btt_018_add_more_than_3_players(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
        switch_group_booking_page: SwitchGroupBookingPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_018")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )

        player_names = [
            v for k, v in sorted(data.items())
            if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
        ]

        for name in player_names:
            booking_confirmation_page.tap_add_player()
            add_a_player_page.tap_search_a_friend()
            add_a_player_page.search_player(name)
            add_a_player_page.select_player(name)
            switch_group_booking_page.tap_close()

        booking_confirmation_page.verify_add_player_button_not_visible()

    # ── TS-BTT-019 ─────────────────────────────────────────────────────────────

    def test_ts_btt_019_host_changes_own_promo(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_019")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        price_before = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
        available_promos_page.apply_promo(data.get("PROMO_NAME"))
        price_after = booking_confirmation_page.get_total_payment()
        assert price_before != price_after, "Expected price to change after applying promo"

    # ── TS-BTT-020 ─────────────────────────────────────────────────────────────

    def test_ts_btt_020_host_changes_promo_for_other_player(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        add_a_player_page: AddAPlayerPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        available_promos_page: AvailablePromosPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_020")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        player_name = data.get("PLAYER_NAME_1")

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.tap_add_player()
        add_a_player_page.tap_search_a_friend()
        add_a_player_page.search_player(player_name)
        add_a_player_page.select_player(player_name)
        switch_group_booking_page.tap_close()
        price_before = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_change_promo(player_name)
        available_promos_page.apply_promo(data.get("PROMO_NAME"))
        price_after = booking_confirmation_page.get_total_payment()
        assert price_before != price_after, "Expected total price to change after applying promo on player"

    # ── TS-BTT-021 ─────────────────────────────────────────────────────────────

    def test_ts_btt_021_host_uses_swing_credits(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_021")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        price_before = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_use_swing_credits()
        price_after = booking_confirmation_page.get_total_payment()
        assert price_before != price_after, "Expected host total to change after applying Swing Credits"

    # ── TS-BTT-022 ─────────────────────────────────────────────────────────────

    def test_ts_btt_022_choose_payment_method(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        select_payment_method_page: SelectPaymentMethodPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_022")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))

    # ── TS-BTT-023 ─────────────────────────────────────────────────────────────

    def test_ts_btt_023_pay_now_successful(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        select_payment_method_page: SelectPaymentMethodPage,
        confirmed_booking_page: ConfirmedBookingPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_023")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_page_loaded()

    # ── TS-BTT-024 ─────────────────────────────────────────────────────────────

    def test_ts_btt_024_verify_booking_confirmed_page(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        select_payment_method_page: SelectPaymentMethodPage,
        confirmed_booking_page: ConfirmedBookingPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_024")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_page_loaded()
        confirmed_booking_page.get_booking_code()
        confirmed_booking_page.verify_golf_course_name(data.get("GOLF_COURSE"))
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)

    # ── TS-BTT-025 ─────────────────────────────────────────────────────────────

    def test_ts_btt_025_finish_redirect_to_activity(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        select_payment_method_page: SelectPaymentMethodPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_025")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.tap_finish()
        activity_page.verify_page_loaded()

    # ── TS-BTT-026 ─────────────────────────────────────────────────────────────

    def test_ts_btt_026_validate_booking_in_activity(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        select_payment_method_page: SelectPaymentMethodPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_BTT_026")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, golf_course_details_page, booking_methods_page, data
        )
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        booking_code = confirmed_booking_page.get_booking_code()
        confirmed_booking_page.tap_finish()
        activity_page.verify_page_loaded()
        activity_page.verify_booking_by_code(booking_code)

    # ── TS-E2E-001 ─────────────────────────────────────────────────────────────

    def test_ts_e2e_001_full_standard_booking_journey(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
        booking_methods_page: BookingMethodsPage,
        booking_confirmation_page: BookingConfirmationPage,
        available_promos_page: AvailablePromosPage,
        add_a_player_page: AddAPlayerPage,
        select_payment_method_page: SelectPaymentMethodPage,
        switch_group_booking_page: SwitchGroupBookingPage,
        confirmed_booking_page: ConfirmedBookingPage,
        activity_page: ActivityPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_E2E_001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")

        # Step 1-2: Navigate and search golf course
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.verify_result_visible(golf_course_name)
        explore_page.tap_result(golf_course_name)

        # Step 3-5: Verify detail page components
        golf_course_details_page.verify_golf_course_name(golf_course_name)
        golf_course_details_page.verify_back_button_visible()
        golf_course_details_page.verify_share_button_visible()
        golf_course_details_page.verify_image_slideshow_visible()
        golf_course_details_page.verify_calendar_visible()

        # Step 6: Select date, session, time slot, book
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()

        # Step 7: Standard Booking
        booking_methods_page.verify_options_displayed()
        booking_methods_page.select_standard_booking()

        # Step 8a: Remove any existing promo from host
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()

        # Step 8b: Add 1 Swing player
        swing_player_name = data.get("PLAYER_NAME_1")
        if swing_player_name:
            booking_confirmation_page.tap_add_player()
            add_a_player_page.add_player_swing(swing_player_name)
            switch_group_booking_page.tap_close()
            no_promo = booking_confirmation_page.verify_no_promo(swing_player_name)
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(swing_player_name)
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()

        # Step 8c: Add 2 manual players (1 with email, 1 without)
        for idx in range(2):
            slot = idx + 1
            first_name = data.get(f"MANUAL_PLAYER_FIRST_NAME_{slot}")
            if not first_name:
                continue
            booking_confirmation_page.tap_add_player()
            add_a_player_page.add_manual_player(
                first_name=first_name,
                last_name=data.get(f"MANUAL_PLAYER_LAST_NAME_{slot}"),
                country_name=data.get(f"MANUAL_PLAYER_COUNTRY_NAME_{slot}"),
                phone_number=data.get(f"MANUAL_PLAYER_PHONE_NUMBER_{slot}"),
                email=data.get(f"MANUAL_PLAYER_EMAIL_{slot}", ""),
            )
            no_promo = booking_confirmation_page.verify_no_promo(first_name)
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(first_name)
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()

        # Step 9: Host changes own promo
        booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
        available_promos_page.apply_promo(data.get("PROMO_HOST"))

        # Step 10: Host changes promo for another player
        if swing_player_name and data.get("PROMO_PLAYER_1"):
            booking_confirmation_page.tap_change_promo(swing_player_name)
            available_promos_page.apply_promo(data.get("PROMO_PLAYER_1"))

        # Step 11: Apply Swing Credits
        booking_confirmation_page.tap_use_swing_credits()

        # Step 12: Select payment method
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()

        # Step 12-13: Pay Now
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()

        # Step 13: Verify Booking Confirmed page
        confirmed_booking_page.verify_page_loaded()
        booking_code = confirmed_booking_page.get_booking_code()
        confirmed_booking_page.verify_golf_course_name(golf_course_name)
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)

        # Step 14-15: Finish → Activity → verify booking
        confirmed_booking_page.tap_finish()
        activity_page.verify_page_loaded()
        activity_page.verify_booking_by_code(booking_code)
