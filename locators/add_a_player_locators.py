class AddAPlayerLocators:
    title_add_a_player = "//XCUIElementTypeOther[@name = 'Add a player']"
    button_close_add_player = "//XCUIElementTypeOther[@name = 'Add a player']/following-sibling::XCUIElementTypeButton[1]"
    button_search_a_friend = "//XCUIElementTypeOther[contains(@name,'Search a friend')]"
    button_add_manually = "//XCUIElementTypeStaticText[contains(@name,'Add manually')]"
    input_search_bar_player_name = "//XCUIElementTypeOther[contains(@name,'Search your friend')]/following-sibling::XCUIElementTypeTextField"
    list_player_name = "//XCUIElementTypeStaticText[contains(@name, 'search result')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeStaticText[contains(@name,'%s')]"
    input_firstname = "//XCUIElementTypeTextField[@name = 'First name']"
    input_lastname = "//XCUIElementTypeTextField[@name = 'Last name']"
    button_dropdown_country_code = "//XCUIElementTypeTextField[contains(@name, 'phone number')]/preceding-sibling::XCUIElementTypeOther//XCUIElementTypeOther"
    input_phone_number = "//XCUIElementTypeTextField[contains(@name,'Enter phone number')]"
    input_email = "//XCUIElementTypeTextField[@name = 'Enter email']"
    button_save_player = "//XCUIElementTypeButton[@name = 'Save player']"
    input_country_code = "//XCUIElementTypeOther[@name = 'Search country code']/following-sibling::XCUIElementTypeTextField"
    label_country_code = "//XCUIElementTypeStaticText[contains(@name, '%s')]"

    label_validation_error_firstname = ""  # TODO: Add XPath locator for first name field validation error message
    label_validation_error_lastname  = ""  # TODO: Add XPath locator for last name field validation error message
    label_validation_error_phone     = ""  # TODO: Add XPath locator for phone number field validation error message

