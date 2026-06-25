import pytest

from helpers.pdf_report_helper import PDFReportHelper
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.explore_page import ExplorePage
from pages.select_country_page import SelectCountryPage
from pages.driving_range_details_page import DrivingRangeDetailsPage
from pages.golf_course_details_page import GolfCourseDetailsPage
from pages.booking_methods_page import BookingMethodsPage
from pages.booking_confirmation_page import BookingConfirmationPage
from pages.booking_details_page import BookingDetailsPage
from pages.add_a_player_page import AddAPlayerPage
from pages.available_promos_page import AvailablePromosPage
from pages.select_payment_method_page import SelectPaymentMethodPage
from pages.switch_group_booking_page import SwitchGroupBookingPage
from pages.confirmed_booking_page import ConfirmedBookingPage
from pages.activity_page import ActivityPage
from pages.event_details_page import EventDetailsPage
from pages.virtual_golf_details_page import VirtualGolfDetailsPage
from pages.marketplace_details_page import MarketplaceDetailsPage
from pages.account_page import AccountPage
from pages.logout_page import LogoutPage
from pages.onboarding_page import OnboardingPage
from pages.swing_pass_page import SwingPassPage
from pages.swing_credits_page import SwingCreditsPage


# ── PDF report (access inside tests to set TC metadata) ───────────────────────

@pytest.fixture
def pdf_report() -> PDFReportHelper:
    return PDFReportHelper.get_instance()


# ── Auth ───────────────────────────────────────────────────────────────────────

@pytest.fixture
def login_page(driver) -> LoginPage:
    return LoginPage(driver)


# ── Home ───────────────────────────────────────────────────────────────────────

@pytest.fixture
def home_page(driver) -> HomePage:
    return HomePage(driver)


# ── Explore & Search ───────────────────────────────────────────────────────────

@pytest.fixture
def explore_page(driver) -> ExplorePage:
    return ExplorePage(driver)

@pytest.fixture
def select_country_page(driver) -> SelectCountryPage:
    return SelectCountryPage(driver)


# ── Venue Details ──────────────────────────────────────────────────────────────

@pytest.fixture
def driving_range_details_page(driver) -> DrivingRangeDetailsPage:
    return DrivingRangeDetailsPage(driver)

@pytest.fixture
def golf_course_details_page(driver) -> GolfCourseDetailsPage:
    return GolfCourseDetailsPage(driver)


# ── Booking Flow ───────────────────────────────────────────────────────────────

@pytest.fixture
def booking_methods_page(driver) -> BookingMethodsPage:
    return BookingMethodsPage(driver)

@pytest.fixture
def booking_confirmation_page(driver) -> BookingConfirmationPage:
    return BookingConfirmationPage(driver)

@pytest.fixture
def booking_details_page(driver) -> BookingDetailsPage:
    return BookingDetailsPage(driver)

@pytest.fixture
def add_a_player_page(driver) -> AddAPlayerPage:
    return AddAPlayerPage(driver)

@pytest.fixture
def available_promos_page(driver) -> AvailablePromosPage:
    return AvailablePromosPage(driver)

@pytest.fixture
def select_payment_method_page(driver) -> SelectPaymentMethodPage:
    return SelectPaymentMethodPage(driver)

@pytest.fixture
def switch_group_booking_page(driver) -> SwitchGroupBookingPage:
    return SwitchGroupBookingPage(driver)

@pytest.fixture
def confirmed_booking_page(driver) -> ConfirmedBookingPage:
    return ConfirmedBookingPage(driver)


# ── Post-Booking ───────────────────────────────────────────────────────────────

@pytest.fixture
def activity_page(driver) -> ActivityPage:
    return ActivityPage(driver)


# ── Event ──────────────────────────────────────────────────────────────────────

@pytest.fixture
def event_details_page(driver) -> EventDetailsPage:
    return EventDetailsPage(driver)


# ── Virtual Golf ───────────────────────────────────────────────────────────────

@pytest.fixture
def virtual_golf_details_page(driver) -> VirtualGolfDetailsPage:
    return VirtualGolfDetailsPage(driver)


# ── Marketplace ────────────────────────────────────────────────────────────────

@pytest.fixture
def marketplace_details_page(driver) -> MarketplaceDetailsPage:
    return MarketplaceDetailsPage(driver)


# ── Account & Logout ───────────────────────────────────────────────────────────

@pytest.fixture
def account_page(driver) -> AccountPage:
    return AccountPage(driver)

@pytest.fixture
def logout_page(driver) -> LogoutPage:
    return LogoutPage(driver)

@pytest.fixture
def onboarding_page(driver) -> OnboardingPage:
    return OnboardingPage(driver)


# ── Swing Pass ─────────────────────────────────────────────────────────────────

@pytest.fixture
def swing_pass_page(driver) -> SwingPassPage:
    return SwingPassPage(driver)

@pytest.fixture
def swing_credits_page(driver) -> SwingCreditsPage:
    return SwingCreditsPage(driver)
