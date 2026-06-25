class BookingDetailsLocators:
    # Header
    booking_details_header = "//XCUIElementTypeOther[@name='Booking details']"
    share_button = "//XCUIElementTypeOther[@name='Booking details']/following-sibling::XCUIElementTypeButton"

    # Booking Summary
    booking_summary_text = "//XCUIElementTypeStaticText[@name='Booking summary']"
    booking_status_upcoming = "//XCUIElementTypeStaticText[@name='UPCOMING']"
    booking_number = "//XCUIElementTypeStaticText[contains(@name, '%s')]"

    # Booking Info (label : value pairs)
    date_label = "//XCUIElementTypeStaticText[@name='Date']"
    date_value = "//XCUIElementTypeStaticText[@name='%s']"
    session_label = "//XCUIElementTypeStaticText[@name='Session']"
    session_value = "//XCUIElementTypeStaticText[@name='%s']"
    preferred_time_label = "//XCUIElementTypeStaticText[@name='Preferred time']"
    preferred_time_value = "//XCUIElementTypeStaticText[@name='%s']"
    no_of_players_label = "//XCUIElementTypeStaticText[@name='No. of players']"
    no_of_players_value = "//XCUIElementTypeStaticText[@name='%d players']"

    # Breakdown Button
    see_complete_breakdown_button = "//XCUIElementTypeButton[@name='See complete breakdown']"

    # Payment Summary
    payment_summary_text = "//XCUIElementTypeStaticText[@name='Payment summary']"
    subtotal = "//XCUIElementTypeStaticText[contains(@name, 'Subtotal')]"
    processing_fee_detail = "//XCUIElementTypeOther[contains(@name, 'Processing fee')]"
    total_payment_detail = "//XCUIElementTypeImage[contains(@name, 'Total payment')]"

    # Swing Credits Earned
    swing_credits_earned_text = "//XCUIElementTypeStaticText[@name='Swing Credits you earned']"
    swing_credits_earned_value = "//XCUIElementTypeOther[@name='%s']"
    swing_credits_notice = "//XCUIElementTypeStaticText[contains(@name, 'Swing Credits will only be issued')]"

    # Receipt & History
    see_receipt_button = "//XCUIElementTypeButton[@name='See receipt']"
    history_text = "//XCUIElementTypeStaticText[@name='History']"
    booking_confirmed_history = "//XCUIElementTypeImage[contains(@name, 'Booking confirmed')]"
