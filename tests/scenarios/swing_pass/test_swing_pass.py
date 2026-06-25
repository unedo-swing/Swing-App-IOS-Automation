import pytest
from helpers.pdf_report_helper import PDFReportHelper
from pages.home_page import HomePage
from pages.swing_pass_page import SwingPassPage


class TestSwingPass:

    # ── Landing page ───────────────────────────────────────────────────────────

    def test_verify_swing_pass_page(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP001", "Swing Pass - Verify Page Content")

        home_page.tap_home()
        home_page.tap_swing_pass()

        swing_pass_page.verify_page_loaded()
        swing_pass_page.verify_main_content()
        swing_pass_page.verify_faq_section()
        swing_pass_page.verify_footer()

    def test_tap_see_all_exclusive_promos(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP002", "Swing Pass - See All Exclusive Promos")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_see_all_exclusive_promos()

    def test_tap_see_all_cashbacks(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP003", "Swing Pass - See All Cashbacks")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_see_all_cashbacks()

    # ── Payment dialog ─────────────────────────────────────────────────────────

    def test_join_via_digitally_on_app(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP004", "Swing Pass - Join via Digitally on the App")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_digitally_on_the_app()
        swing_pass_page.verify_join_page_loaded()

    def test_join_via_manually_transfer(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP005", "Swing Pass - Join via Manually Transfer")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_manually_transfer()

    def test_close_payment_dialog(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP006", "Swing Pass - Close Payment Dialog")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_close_payment_dialog()
        swing_pass_page.verify_page_loaded()

    # ── Join page (billing & terms) ────────────────────────────────────────────

    def test_verify_join_page_content(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP007", "Swing Pass - Verify Join Page Content")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_digitally_on_the_app()

        swing_pass_page.verify_join_page_loaded()
        swing_pass_page.verify_billing_method_section()
        swing_pass_page.verify_terms_section()

    def test_select_most_popular_billing(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP008", "Swing Pass - Select Most Popular Billing")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_digitally_on_the_app()
        swing_pass_page.verify_join_page_loaded()
        swing_pass_page.tap_most_popular_billing()
        swing_pass_page.tap_select_billing_method()
        swing_pass_page.tap_terms_toggle()
        swing_pass_page.tap_slide_to_confirm()

    # ── Promo code ─────────────────────────────────────────────────────────────

    def test_apply_promo_code(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP009", "Swing Pass - Apply Promo Code")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_digitally_on_the_app()
        swing_pass_page.verify_join_page_loaded()
        swing_pass_page.apply_promo_code("SWING2026")

    def test_close_promo_code_sheet(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        swing_pass_page: SwingPassPage,
    ):
        pdf_report.set_metadata("TC_SP010", "Swing Pass - Close Promo Code Sheet")

        home_page.tap_home()
        home_page.tap_swing_pass()
        swing_pass_page.verify_page_loaded()
        swing_pass_page.tap_join_swing_pass()
        swing_pass_page.verify_payment_dialog_loaded()
        swing_pass_page.tap_digitally_on_the_app()
        swing_pass_page.verify_join_page_loaded()
        swing_pass_page.tap_add_promo_code()
        swing_pass_page.verify_promo_code_sheet_loaded()
        swing_pass_page.tap_close_promo_code_sheet()
        swing_pass_page.verify_join_page_loaded()
