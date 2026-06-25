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


SHEET = "Driving_Range"


class TestBookingDrivingRange:
    
    @pytest.mark.debug_only
    def test_booking_driving_range_time_based(
        self,
        pdf_report: PDFReportHelper,
        home_page : HomePage,
        explore_page : ExplorePage,
        driving_range_details_page : DrivingRangeDetailsPage,
        booking_confirmation_page : BookingConfirmationPage,
        confirmed_booking_page : ConfirmedBookingPage,
        select_payment_method_page : SelectPaymentMethodPage
        
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_0001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")
        
        home_page.tap_home()
        home_page.tap_book_driving_range()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.tap_result(golf_course_name)
        driving_range_details_page.verify_page_loaded()
        driving_range_details_page.tap_open_calendar(golf_course_name)
        driving_range_details_page.tap_date_in_calender(data.get("DATE"))
        driving_range_details_page.select_bay(data.get("BAY_TYPE"))
        driving_range_details_page.select_duration(data.get("TIME_SLOT"))
        driving_range_details_page.tap_book_driving_range()
        total_bay = int(data.get("BAYS_TOTAL"))
        
        if total_bay > 1:
            for i in range(1,total_bay):
                driving_range_details_page.tap_plus_bays()
        
        
        driving_range_details_page.tap_confirm_bays()
        booking_confirmation_page.verify_page_loaded()
        booking_confirmation_page.tap_add_rental_add_on(data.get("ADD_ONS"))
        booking_confirmation_page.enter_notes(data.get("NOTES"))
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_total_payment(total_payment)
        confirmed_booking_page.tap_finish()
        
        