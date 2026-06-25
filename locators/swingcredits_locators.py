class SwingcreditsLocators:
    # Header
    swing_credits_header = "//XCUIElementTypeOther[@name='Swing Credits']"
    button_arrow_back = "//XCUIElementTypeOther[@name='Swing Credits']/preceding-sibling::XCUIElementTypeButton"

    # Credits Balance
    credits_balance = "//XCUIElementTypeStaticText[@name='0']"
    make_first_booking_text = "//XCUIElementTypeImage[@name='Make your first booking to earn Swing Credits!']"

    # Always Use Swing Credits Toggle
    always_use_swing_credits_toggle = "//XCUIElementTypeSwitch[contains(@name, 'Always use Swing Credits')]"

    # Buttons
    see_all_cashbacks_button = "//XCUIElementTypeButton[@name='See all cashbacks']"
    learn_more_button = "//XCUIElementTypeButton[@name='Learn more']"
    see_history_button = "//XCUIElementTypeButton[@name='See history']"

    # Redeem Section
    redeem_swing_credits_text = "//XCUIElementTypeStaticText[@name='Redeem your Swing Credits']"

    # Redeem Items (using contains for \n)
    redeem_item = "//XCUIElementTypeOther[contains(@name, '%s')]"
