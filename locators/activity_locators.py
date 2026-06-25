class ActivityLocators:
    title_activity = "//XCUIElementTypeOther[@name='Activity']"
    tab_driving_range = "//XCUIElementTypeImage[contains(@name, 'Driving range')]"
    tab_virtual_golf = "//XCUIElementTypeImage[contains(@name, 'Virtual golf')]"
    tab_tee_time = "//XCUIElementTypeImage[contains(@name, 'Tee time')]"
    tab_event = "//XCUIElementTypeImage[contains(@name, 'Event')]"
    tab_marketplace = "//XCUIElementTypeImage[contains(@name, 'Marketplace')]"
    list_card_activity   = "//XCUIElementTypeImage[contains(@name, '%s') and contains(@name, '%s') and contains(@name, '%s') and contains(@name, '%s')]"
    list_booking_by_code = ""  # TODO: Add XPath locator for booking card matched by booking code (supports %s for code)
