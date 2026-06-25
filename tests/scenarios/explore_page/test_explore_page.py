import pytest
from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.home_page import HomePage
from pages.explore_page import ExplorePage

SHEET = "EXPLORE_PAGE"

class TestExplorePage:
    def test_verify_nearest_golf_course_tee_time(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_0001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.scroll_and_verify_km_ordering()
    
    
    def test_verify_nearest_golf_course_swing_pass_partners_tee_time(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_0002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_show_only_swing_pass_partners()
        explore_page.verify_no_venues_without_swing_pass()
        