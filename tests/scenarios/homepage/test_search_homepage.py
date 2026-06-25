import pytest
from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.home_page import HomePage
from pages.explore_page import ExplorePage
from pages.select_country_page import SelectCountryPage
from pages.driving_range_details_page import DrivingRangeDetailsPage
from pages.golf_course_details_page import GolfCourseDetailsPage
from pages.event_details_page import EventDetailsPage

SHEET = "Homepage"


class TestSearchHomepage:

    def test_search_driving_range_ID(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        select_country_page: SelectCountryPage,
        explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()    
        home_page.tap_country_button()
        select_country_page.select_country(data.get("COUNTRY"))
        home_page.tap_search_bar()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        driving_range_details_page.verify_page_loaded()
        driving_range_details_page.verify_driving_range_name(data.get("SEARCH_VALUE", ""))

    def test_search_golf_courses_ID(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        select_country_page: SelectCountryPage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_country_button()
        select_country_page.select_country(data.get("COUNTRY"))
        home_page.tap_search_bar()
        explore_page.tap_tee_time()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        golf_course_details_page.verify_page_loaded()
        golf_course_details_page.verify_golf_course_name(data.get("SEARCH_VALUE", ""))
    
    def test_search_event_ID(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        select_country_page: SelectCountryPage,
        explore_page: ExplorePage,
        event_details_page: EventDetailsPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_country_button()
        select_country_page.select_country(data.get("COUNTRY"))
        home_page.tap_search_bar()
        explore_page.tap_event()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        event_details_page.verify_page_loaded()
        event_details_page.verify_event_name(data.get("SEARCH_VALUE", ""))
        
    
    
    def test_search_driving_range_MY(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        select_country_page: SelectCountryPage,
        explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00004")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_country_button()
        select_country_page.select_country(data.get("COUNTRY"))
        home_page.tap_search_bar()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        driving_range_details_page.verify_page_loaded()
        driving_range_details_page.verify_driving_range_name(data.get("SEARCH_VALUE", ""))

    def test_search_golf_courses_MY(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        select_country_page: SelectCountryPage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00005")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_country_button()
        select_country_page.select_country(data.get("COUNTRY"))
        home_page.tap_search_bar()
        explore_page.tap_tee_time()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        golf_course_details_page.verify_page_loaded()
        golf_course_details_page.verify_golf_course_name(data.get("SEARCH_VALUE", ""))
    
    def test_search_event_MY(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        select_country_page: SelectCountryPage,
        explore_page: ExplorePage,
        event_details_page: EventDetailsPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00006")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_country_button()
        select_country_page.select_country(data.get("COUNTRY"))
        home_page.tap_search_bar()
        explore_page.tap_event()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        event_details_page.verify_page_loaded()
        event_details_page.verify_event_name(data.get("SEARCH_VALUE", ""))
    
    
