import pytest
from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.home_page import HomePage
from pages.explore_page import ExplorePage
from pages.driving_range_details_page import DrivingRangeDetailsPage
from pages.booking_confirmation_page import BookingConfirmationPage
from pages.confirmed_booking_page import ConfirmedBookingPage
from pages.select_payment_method_page import SelectPaymentMethodPage
from pages.activity_page import ActivityPage
from pages.booking_details_page import BookingDetailsPage

SHEET = "Driving_Range"


class TestBookingDrivingRange:

    # ── Shared helpers ─────────────────────────────────────────────────────────

    def _navigate_to_booking_confirmation(
        self, home_page: HomePage, explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
        booking_confirmation_page: BookingConfirmationPage,
        data: dict,
    ):
        golf_course = data.get("GOLF_COURSE")
        home_page.tap_home()
        home_page.tap_book_driving_range()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course)
        explore_page.verify_result_visible(golf_course)
        explore_page.tap_result(golf_course)
        driving_range_details_page.verify_page_loaded()
        driving_range_details_page.tap_open_calendar(golf_course)
        driving_range_details_page.tap_date_in_calender(data.get("DATE"))
        driving_range_details_page.select_bay(data.get("BAY_TYPE"))
        driving_range_details_page.select_duration(data.get("TIME_SLOT"))
        driving_range_details_page.tap_book_driving_range()

        total_bay = int(data.get("BAYS_TOTAL", 1))
        for _ in range(total_bay - 1):
            driving_range_details_page.tap_plus_bays()

        driving_range_details_page.tap_confirm_bays()
        booking_confirmation_page.verify_page_loaded()

    def _complete_booking(
        self, data: dict,
        booking_confirmation_page: BookingConfirmationPage,
        select_payment_method_page: SelectPaymentMethodPage,
        confirmed_booking_page: ConfirmedBookingPage,
    ):
        booking_confirmation_page.tap_add_rental_add_on(data.get("ADD_ONS", ""))
        if data.get("NOTES"):
            booking_confirmation_page.enter_notes(data.get("NOTES"))
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_total_payment(total_payment)
        booking_number = confirmed_booking_page.get_booking_code()
        confirmed_booking_page.tap_finish()
        return booking_number

    def _verify_activity(
        self, data: dict, home_page: HomePage, activity_page: ActivityPage,
    ):
        home_page.tap_activity()
        activity_page.verify_page_loaded()
        activity_page.tap_driving_range_tab()
        activity_page.verify_booking_card(
            data.get("GOLF_COURSE"),
            data.get("DATE"),
            data.get("TIME_SLOT"),
            "Upcoming",
        )
        
    def _verify_activity_and_details(
        self, data, home_page, activity_page, booking_details_page, booking_number,
    ):
        time_start = data.get("TIME_SLOT", "").split(",")[0]
        home_page.tap_activity()
        activity_page.verify_page_loaded()
        activity_page.tap_driving_range_tab()
        activity_page.verify_booking_card(data.get("GOLF_COURSE"), data.get("DATE"), time_start, "Upcoming")
        activity_page.tap_booking_card(data.get("GOLF_COURSE"), data.get("DATE"), time_start, "Upcoming")
        booking_details_page.verify_page_loaded()
        booking_details_page.verify_booking_number(booking_number)


    # ── TC_DR001: 1 bay without add-ons ───────────────────────────────────────

    @pytest.mark.skip
    def test_dr001_booking_1_bay_without_addons(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
        booking_confirmation_page: BookingConfirmationPage,
        confirmed_booking_page: ConfirmedBookingPage,
        select_payment_method_page: SelectPaymentMethodPage,
        activity_page: ActivityPage,
        booking_details_page : BookingDetailsPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_DR001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, driving_range_details_page, booking_confirmation_page, data
        )
        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_DR002: 2 bays without add-ons ──────────────────────────────────────

    # @pytest.mark.skip
    def test_dr002_booking_2_bays_without_addons(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
        booking_confirmation_page: BookingConfirmationPage,
        confirmed_booking_page: ConfirmedBookingPage,
        select_payment_method_page: SelectPaymentMethodPage,
        activity_page: ActivityPage,
        booking_details_page : BookingDetailsPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_DR002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, driving_range_details_page, booking_confirmation_page, data
        )
        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)

    # ── TC_DR003: 1 bay with add-ons ──────────────────────────────────────────

    @pytest.mark.skip
    def test_dr003_booking_1_bay_with_addons(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
        booking_confirmation_page: BookingConfirmationPage,
        confirmed_booking_page: ConfirmedBookingPage,
        select_payment_method_page: SelectPaymentMethodPage,
        activity_page: ActivityPage,
        booking_details_page : BookingDetailsPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_DR003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._navigate_to_booking_confirmation(
            home_page, explore_page, driving_range_details_page, booking_confirmation_page, data
        )
        booking_number = self._complete_booking(
            data, booking_confirmation_page, select_payment_method_page, confirmed_booking_page
        )
        self._verify_activity_and_details(data, home_page, activity_page, booking_details_page, booking_number)
