class BookingConfirmationLocators:
    label_booking_confirmation = "//XCUIElementTypeOther[@name = 'Booking confirmation']"
    button_arrow_back = "//XCUIElementTypeOther[@name = 'Booking confirmation']/"
    button_change_booking_method_standard_booking = "//XCUIElementTypeStaticText[@name = 'Standard Booking']/following-sibling::XCUIElementTypeButton"
    button_change_booking_method_group_booking = "//XCUIElementTypeStaticText[@name = 'Group Booking']/following-sibling::XCUIElementTypeButton"
    button_change_promo = "//XCUIElementTypeImage[contains(@name, '%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeOther"
    button_used_credit = "//XCUIElementTypeImage[contains(@name, 'QA Auto Mation')]/following-sibling::XCUIElementTypeSwitch"
    button_add_a_player = "//XCUIElementTypeButton[@name = 'Add a player']"
    input_notes_to_golf_course = "//XCUIElementTypeTextField[contains(@name, 'Add notes to')]"
    button_change_payment_method = "//XCUIElementTypeStaticText[contains(@name,'Price details')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeButton" #"//XCUIElementTypeButton[contains(@name,'Change')]"
    label_price_player = "//XCUIElementTypeImage[contains(@name,'%s')]"
    label_processing_fee = "//XCUIElementTypeStaticText[contains(@name,'Processing fee')]"
    label_total_payment = "//XCUIElementTypeStaticText[contains(@name,'Total payment')]"
    label_final_price = "//XCUIElementTypeStaticText[contains(@name,'Total payment')]"
    label_final_swing_credits = "//XCUIElementTypeButton[@name = 'Pay now']/preceding-sibling::XCUIElementTypeOther[1]/XCUIElementTypeOther"
    button_info_swing_credits = "//XCUIElementTypeButton[@name = 'Pay now']/preceding-sibling::XCUIElementTypeOther[1]/XCUIElementTypeImage[2]"
    button_pay_now = "//XCUIElementTypeButton[@name = 'Pay now']"
    label_minimum_player = "//XCUIElementTypeStaticText[contains(@name,'minimum players is %s')]"
    button_proceed_to_pay        = "//XCUIElementTypeButton[@name='Proceed to Pay']"
    use_swing_credits_toggle = "//XCUIElementTypeSwitch[contains(@name, 'Swing Credits')]"

    
    # Driving Range
    button_minus_rentals_add_ons = '//XCUIElementTypeOther[contains(@name, "%s")]/following-sibling::XCUIElementTypeButton[1]'
    button_add_rentals_add_ons = '//XCUIElementTypeOther[contains(@name, "%s")]/following-sibling::XCUIElementTypeButton[2]'
    label_sub_total = "//XCUIElementTypeStaticText[@name = 'Subtotal']/following-sibling::XCUIElementTypeStaticText[1]"
    button_using_credit_driving_range = "//XCUIElementTypeStaticText[contains(@name,'Price details')]/following-sibling::XCUIElementTypeSwitch"
    button_change_promo_driving = "//XCUIElementTypeStaticText[contains(@name,'Price details')]/following-sibling::XCUIElementTypeOther[2]//XCUIElementTypeOther"
    
    
    # Venue & Booking Details
    venue_name = "//XCUIElementTypeStaticText[@name='%s']"
    booking_date = "//XCUIElementTypeStaticText[contains(@name, '%s')]"
    booking_session = "//XCUIElementTypeStaticText[contains(@name, '%s')]"
    booking_preferred_time = "//XCUIElementTypeStaticText[contains(@name, '%s')]"
    
    player_name_swing_pass = "//XCUIElementTypeImage[contains(@name, '%s') and contains(@name, 'Swing Pass member')]"
    player_name_regular = "//XCUIElementTypeImage[contains(@name, '%s') and contains(@name, 'Regular Swing player')]"
    player_manual_added = "//XCUIElementTypeImage[contains(@name, '%s') and contains(@name, 'Manually added player')]"
    
    player_published_rate = "//XCUIElementTypeImage[contains(@name, '%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeStaticText[1]"
    player_promo_name = "//XCUIElementTypeImage[contains(@name, '%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeStaticText[2]"
    player_swing_credits_used = "//XCUIElementTypeImage[contains(@name, '%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeStaticText[1]"
