import pytest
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

SHEET = "TeeTime"


class TestBookingTeeTime:
    
    def test_booking_tee_time_standard_swing_without_promo(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page : GolfCourseDetailsPage,
        booking_methods_page : BookingMethodsPage,
        booking_confirmation_page : BookingConfirmationPage,
        available_promos_page : AvailablePromosPage,
        add_a_player_page : AddAPlayerPage,
        select_payment_method_page : SelectPaymentMethodPage,
        switch_group_booking_page : SwitchGroupBookingPage,
        confirmed_booking_page : ConfirmedBookingPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00004")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")
        
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.verify_result_visible(golf_course_name)
        explore_page.tap_result(golf_course_name)
        golf_course_details_page.verify_golf_course_name(golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_standard_booking()
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        
        player_names = [
            v for k, v in sorted(data.items())
            if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
        ]

        for name in player_names:
            booking_confirmation_page.tap_add_player()         # step: "Tap Add a Player"
            add_a_player_page.tap_search_a_friend()
            add_a_player_page.search_player(name)
            add_a_player_page.select_player(name)
            
            switch_group_booking_page.tap_close()
            no_promo = booking_confirmation_page.verify_no_promo(name)
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(name)
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()
        
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)
        confirmed_booking_page.tap_finish()
    
    def test_booking_tee_time_standard_invite_1_player_swing_without_promo(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page : GolfCourseDetailsPage,
        booking_methods_page : BookingMethodsPage,
        booking_confirmation_page : BookingConfirmationPage,
        available_promos_page : AvailablePromosPage,
        add_a_player_page : AddAPlayerPage,
        select_payment_method_page : SelectPaymentMethodPage,
        switch_group_booking_page : SwitchGroupBookingPage,
        confirmed_booking_page : ConfirmedBookingPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")
        
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.verify_result_visible(golf_course_name)
        explore_page.tap_result(golf_course_name)
        golf_course_details_page.verify_golf_course_name(golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_standard_booking()
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        
        player_names = [
            v for k, v in sorted(data.items())
            if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
        ]

        for name in player_names:
            booking_confirmation_page.tap_add_player()         # step: "Tap Add a Player"
            add_a_player_page.tap_search_a_friend()
            add_a_player_page.search_player(name)
            add_a_player_page.select_player(name)
            
            switch_group_booking_page.tap_close()
            no_promo = booking_confirmation_page.verify_no_promo(name)
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(name)
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()
        
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)
        confirmed_booking_page.tap_finish()
    
    # @pytest.mark.run_only
    def test_booking_tee_time_standard_invite_2_player_swing_without_promo(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page : GolfCourseDetailsPage,
        booking_methods_page : BookingMethodsPage,
        booking_confirmation_page : BookingConfirmationPage,
        available_promos_page : AvailablePromosPage,
        add_a_player_page : AddAPlayerPage,
        select_payment_method_page : SelectPaymentMethodPage,
        switch_group_booking_page : SwitchGroupBookingPage,
        confirmed_booking_page : ConfirmedBookingPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")
        
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.verify_result_visible(golf_course_name)
        explore_page.tap_result(golf_course_name)
        golf_course_details_page.verify_golf_course_name(golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_standard_booking()
        
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        
        player_names = [
            v for k, v in sorted(data.items())
            if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
        ]

        for name in player_names:
            booking_confirmation_page.tap_add_player()         # step: "Tap Add a Player"
            add_a_player_page.tap_search_a_friend()
            add_a_player_page.search_player(name)
            add_a_player_page.select_player(name)
            
            switch_group_booking_page.tap_close()
            no_promo = booking_confirmation_page.verify_no_promo(name)
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(name)
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()
        
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)
        confirmed_booking_page.tap_finish()
    
    
    def test_booking_tee_time_standard_invite_3_player_swing_without_promo(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page : GolfCourseDetailsPage,
        booking_methods_page : BookingMethodsPage,
        booking_confirmation_page : BookingConfirmationPage,
        available_promos_page : AvailablePromosPage,
        add_a_player_page : AddAPlayerPage,
        select_payment_method_page : SelectPaymentMethodPage,
        switch_group_booking_page : SwitchGroupBookingPage,
        confirmed_booking_page : ConfirmedBookingPage
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_00003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))
        golf_course_name = data.get("GOLF_COURSE")
        
        home_page.tap_home()
        home_page.tap_book_tee_time()
        explore_page.tap_search_bar()
        explore_page.type_search(golf_course_name)
        explore_page.verify_result_visible(golf_course_name)
        explore_page.tap_result(golf_course_name)
        golf_course_details_page.verify_golf_course_name(golf_course_name)
        golf_course_details_page.tap_open_calendar(golf_course_name)
        golf_course_details_page.tap_date_in_calender(data.get("DATE"))
        golf_course_details_page.tap_session_button(data.get("SESSION"))
        golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
        golf_course_details_page.tap_book_tee_time()
        booking_methods_page.select_standard_booking()
        
        no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
        if no_promo != "Apply a promo":
            booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
            available_promos_page.tap_remove_promo()
            available_promos_page.tap_back()
        
        player_names = [
            v for k, v in sorted(data.items())
            if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
        ]

        for name in player_names:
            booking_confirmation_page.tap_add_player()         # step: "Tap Add a Player"
            add_a_player_page.tap_search_a_friend()
            add_a_player_page.search_player(name)
            add_a_player_page.select_player(name)
            
            switch_group_booking_page.tap_close()
            no_promo = booking_confirmation_page.verify_no_promo(name)
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(name)
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()
        
        booking_confirmation_page.tap_change_payment_method()
        select_payment_method_page.verify_page_loaded()
        select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
        total_payment = booking_confirmation_page.get_total_payment()
        booking_confirmation_page.tap_pay_now()
        booking_confirmation_page.tap_proceed_to_pay()
        confirmed_booking_page.tap_not_now()
        confirmed_booking_page.verify_date(data.get("DATE"))
        confirmed_booking_page.verify_total_payment(total_payment)
        confirmed_booking_page.tap_finish()
    
    # @pytest.mark.run_only
    def test_booking_tee_time_with_minimum_player(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page : GolfCourseDetailsPage,
        booking_methods_page : BookingMethodsPage,
        booking_confirmation_page : BookingConfirmationPage,
        available_promos_page : AvailablePromosPage,
        select_payment_method_page : SelectPaymentMethodPage,
        add_a_player_page : AddAPlayerPage,
        switch_group_booking_page : SwitchGroupBookingPage
    ): 
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        pdf_report.set_metadata(rows[0].get("TC_ID"), "Booking Tee Time - Minimum Player")
        for i, row in enumerate(rows):
            if i > 0:
                home_page.restart_app()
            section_title = f"{row.get('TC_ID')} — {row.get('TC_NAME')}"
            pdf_report.start_section(section_title)
            golf_course_name = row.get("GOLF_COURSE")
            
            home_page.tap_home()
            home_page.tap_book_tee_time()
            explore_page.tap_search_bar()
            explore_page.type_search(golf_course_name)
            explore_page.verify_result_visible(golf_course_name)
            explore_page.tap_result(golf_course_name)
            golf_course_details_page.verify_golf_course_name(golf_course_name)
            golf_course_details_page.tap_open_calendar(golf_course_name)
            golf_course_details_page.tap_date_in_calender(row.get("DATE"))
            golf_course_details_page.tap_session_button(row.get("SESSION"))
            golf_course_details_page.tap_slot_time(row.get("TIME_SLOT"))
            golf_course_details_page.tap_book_tee_time()
            booking_methods_page.select_standard_booking()
            booking_confirmation_page.verify_label_minimum_player(row.get("MINIMUM_PLAYER"))
            
            no_promo = booking_confirmation_page.verify_no_promo(row.get("PLAYER_NAME_HOST", ""))
            if no_promo != "Apply a promo":
                booking_confirmation_page.tap_change_promo(row.get("PLAYER_NAME_HOST", ""))
                available_promos_page.tap_remove_promo()
                available_promos_page.tap_back()
            
            player_names = [
                v for k, v in sorted(row.items())
                if k.startswith("PLAYER_NAME_") and k != "PLAYER_NAME_HOST" and v
            ]

            for name in player_names:
                booking_confirmation_page.tap_add_player()         # step: "Tap Add a Player"
                add_a_player_page.tap_search_a_friend()
                add_a_player_page.search_player(name)
                add_a_player_page.select_player(name)
                
                switch_group_booking_page.tap_close()
                no_promo = booking_confirmation_page.verify_no_promo(name)
                if no_promo != "Apply a promo":
                    booking_confirmation_page.tap_change_promo(name)
                    available_promos_page.tap_remove_promo()
                    available_promos_page.tap_back()

            booking_confirmation_page.tap_change_payment_method()
            select_payment_method_page.verify_page_loaded()
            select_payment_method_page.select_payment_method(row.get("PAYMENT_METHOD"))
            booking_confirmation_page.tap_pay_now()
            booking_confirmation_page.verify_label_minimum_player(row.get("MINIMUM_PLAYER"))
            
        
    @pytest.mark.run_only
    def test_booking_tee_time_standard_invite_player_swing_without_promo(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        explore_page: ExplorePage,
        golf_course_details_page : GolfCourseDetailsPage,
        booking_methods_page : BookingMethodsPage,
        booking_confirmation_page : BookingConfirmationPage,
        available_promos_page : AvailablePromosPage,
        add_a_player_page : AddAPlayerPage,
        select_payment_method_page : SelectPaymentMethodPage,
        switch_group_booking_page : SwitchGroupBookingPage,
        confirmed_booking_page : ConfirmedBookingPage
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        pdf_report.set_metadata(rows[0].get("TC_ID"), "Booking Tee Time - Standard Booking")

        for i, data in enumerate(rows):
            if i > 0:
                home_page.restart_app()

            section_title = f"{data.get('TC_ID')} — {data.get('TC_NAME')}"
            pdf_report.start_section(section_title)

            try:
                golf_course_name = data.get("GOLF_COURSE")

                home_page.tap_home()
                home_page.tap_book_tee_time()
                explore_page.tap_search_bar()
                explore_page.type_search(golf_course_name)
                explore_page.verify_result_visible(golf_course_name)
                explore_page.tap_result(golf_course_name)
                golf_course_details_page.verify_golf_course_name(golf_course_name)
                golf_course_details_page.tap_open_calendar(golf_course_name)
                golf_course_details_page.tap_date_in_calender(data.get("DATE"))
                golf_course_details_page.tap_session_button(data.get("SESSION"))
                golf_course_details_page.tap_slot_time(data.get("TIME_SLOT"))
                golf_course_details_page.tap_book_tee_time()
                booking_methods_page.select_standard_booking()

                no_promo = booking_confirmation_page.verify_no_promo(data.get("PLAYER_NAME_HOST", ""))
                if no_promo != "Apply a promo":
                    booking_confirmation_page.tap_change_promo(data.get("PLAYER_NAME_HOST", ""))
                    available_promos_page.tap_remove_promo()
                    available_promos_page.tap_back()

                for idx in range(3):
                    player_name = data.get(f"PLAYER_NAME_{idx + 1}")
                    if not player_name:
                        continue
                    booking_confirmation_page.tap_add_player()
                    add_a_player_page.add_player_swing(player_name)
                    switch_group_booking_page.tap_close()
                    no_promo = booking_confirmation_page.verify_no_promo(player_name)
                    if no_promo != "Apply a promo":
                        booking_confirmation_page.tap_change_promo(player_name)
                        available_promos_page.tap_remove_promo()
                        available_promos_page.tap_back()

                for idx in range(3):
                    first_name = data.get(f"MANUAL_PLAYER_FIRST_NAME_{idx + 1}")
                    if not first_name:
                        continue
                    last_name    = data.get(f"MANUAL_PLAYER_LAST_NAME_{idx + 1}")
                    country_name = data.get(f"MANUAL_PLAYER_COUNTRY_NAME_{idx + 1}")
                    phone_number = data.get(f"MANUAL_PLAYER_PHONE_NUMBER_{idx + 1}")
                    email        = data.get(f"MANUAL_PLAYER_EMAIL_{idx + 1}")
                    booking_confirmation_page.tap_add_player()
                    add_a_player_page.add_manual_player(first_name, last_name, country_name, phone_number, email)
                    no_promo = booking_confirmation_page.verify_no_promo(first_name)
                    if no_promo != "Apply a promo":
                        booking_confirmation_page.tap_change_promo(first_name)
                        available_promos_page.tap_remove_promo()
                        available_promos_page.tap_back()

                booking_confirmation_page.tap_change_payment_method()
                select_payment_method_page.verify_page_loaded()
                select_payment_method_page.select_payment_method(data.get("PAYMENT_METHOD"))
                total_payment = booking_confirmation_page.get_total_payment()
                booking_confirmation_page.tap_pay_now()
                booking_confirmation_page.tap_proceed_to_pay()
                confirmed_booking_page.tap_not_now()
                confirmed_booking_page.verify_date(data.get("DATE"))
                confirmed_booking_page.verify_total_payment(total_payment)
                confirmed_booking_page.tap_finish()

            except Exception as exc:
                pdf_report.add_step(
                    f"FAILED: {type(exc).__name__} — {str(exc)[:120]}",
                    home_page.screenshot(f"FAIL_{data.get('TC_ID')}"),
                    "FAIL",
                )
        
        
        
        
        
        
            
        
        
        
        
        
        