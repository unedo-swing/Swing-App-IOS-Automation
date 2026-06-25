import pytest
from helpers.pdf_report_helper import PDFReportHelper
from pages.home_page import HomePage
from pages.swing_credits_page import SwingCreditsPage


class TestSwingCredits:

    def test_verify_swing_credits_page(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC001", "Swing Credits - Verify Page Content")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.verify_credits_balance()
        swing_credits_page.verify_redeem_section()

    def test_verify_make_first_booking_text(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC002", "Swing Credits - Verify Make First Booking Text")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.verify_make_first_booking_text()

    def test_tap_always_use_swing_credits_toggle(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC003", "Swing Credits - Toggle Always Use Swing Credits")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.tap_always_use_swing_credits_toggle()

    def test_tap_see_all_cashbacks(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC004", "Swing Credits - See All Cashbacks")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.tap_see_all_cashbacks()

    def test_tap_learn_more(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC005", "Swing Credits - Learn More")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.tap_learn_more()

    def test_tap_see_history(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC006", "Swing Credits - See History")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.tap_see_history()

    def test_tap_back(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_credits_page: SwingCreditsPage,
    ):
        pdf_report.set_metadata("TC_SC007", "Swing Credits - Tap Back")

        home_page.tap_home()
        home_page.tap_swing_credit()
        swing_credits_page.verify_page_loaded()
        swing_credits_page.tap_back()
        home_page.wait_until_loaded()
