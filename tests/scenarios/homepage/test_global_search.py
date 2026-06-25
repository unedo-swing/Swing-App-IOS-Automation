from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.home_page import HomePage
from pages.explore_page import ExplorePage
from pages.select_country_page import SelectCountryPage
from pages.driving_range_details_page import DrivingRangeDetailsPage
from pages.virtual_golf_details_page import VirtualGolfDetailsPage
from pages.golf_course_details_page import GolfCourseDetailsPage
from pages.event_details_page import EventDetailsPage
from pages.marketplace_details_page import MarketplaceDetailsPage

SHEET = "GlobalSearch"


class TestGlobalSearch:

    # ── TS-HOME-001 ────────────────────────────────────────────────────────────

    def test_ts_home_001_search_driving_range(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.verify_result_visible(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-002 ────────────────────────────────────────────────────────────

    def test_ts_home_002_open_driving_range_detail(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        driving_range_details_page: DrivingRangeDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        driving_range_details_page.verify_page_loaded()
        driving_range_details_page.verify_driving_range_name(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-003 ────────────────────────────────────────────────────────────

    def test_ts_home_003_search_virtual_golf(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_virtual_golf()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.verify_result_visible(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-004 ────────────────────────────────────────────────────────────

    def test_ts_home_004_open_virtual_golf_detail(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        virtual_golf_details_page: VirtualGolfDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_004")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_virtual_golf()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        virtual_golf_details_page.verify_page_loaded()
        virtual_golf_details_page.verify_virtual_golf_name(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-005 ────────────────────────────────────────────────────────────

    def test_ts_home_005_search_golf_course(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_005")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_tee_time()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.verify_result_visible(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-006 ────────────────────────────────────────────────────────────

    def test_ts_home_006_open_golf_course_detail(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_006")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_tee_time()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        golf_course_details_page.verify_page_loaded()
        golf_course_details_page.verify_golf_course_name(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-007 ────────────────────────────────────────────────────────────

    def test_ts_home_007_search_event(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_007")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_event()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.verify_result_visible(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-008 ────────────────────────────────────────────────────────────

    def test_ts_home_008_open_event_detail(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        event_details_page: EventDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_008")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_event()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        event_details_page.verify_page_loaded()
        event_details_page.verify_event_name(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-009 ────────────────────────────────────────────────────────────

    def test_ts_home_009_search_marketplace(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_009")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_marketplace()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.verify_result_visible(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-010 ────────────────────────────────────────────────────────────

    def test_ts_home_010_open_marketplace_detail(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        marketplace_details_page: MarketplaceDetailsPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_010")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.tap_marketplace()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.tap_result(data.get("SEARCH_VALUE", ""))
        marketplace_details_page.verify_page_loaded()
        marketplace_details_page.verify_item_name(data.get("SEARCH_VALUE", ""))

    # ── TS-HOME-011 ────────────────────────────────────────────────────────────

    def test_ts_home_011_search_no_result(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TS_HOME_011")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        home_page.tap_home()
        home_page.tap_search_bar()
        explore_page.type_search(data.get("SEARCH_VALUE", ""))
        explore_page.verify_no_results()
