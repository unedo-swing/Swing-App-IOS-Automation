class DrivingRangeDetailsLocators:
    title_driving_range_details = "//XCUIElementTypeOther[@name='Driving range details']"
    button_arrow_back = "//XCUIElementTypeOther[@name='Driving range details']/preceding-sibling::XCUIElementTypeButton"
    button_share_driving_range = "//XCUIElementTypeOther[@name='Driving range details']/following-sibling::XCUIElementTypeButton"
    label_driving_range_name = "//XCUIElementTypeStaticText[@name = '%s']"
    list_bay_driving_range = '//XCUIElementTypeImage[contains(@name,"%s")]'
    list_time_duration = '//XCUIElementTypeStaticText[@name="%s"]'
    button_book_driving_range = "//XCUIElementTypeButton[@name = 'Book driving range']"
    button_minus_number_bays = "//XCUIElementTypeStaticText[@name = 'Number of bays']/following-sibling::XCUIElementTypeButton[1]"
    button_plus_number_bays = "//XCUIElementTypeStaticText[@name = 'Number of bays']/following-sibling::XCUIElementTypeButton[2]"
    button_confirm_bays = "//XCUIElementTypeButton[@name = 'Confirm bays']"
    text_number_of_bays = "//XCUIElementTypeStaticText[@name = 'Number of bays']/following-sibling::XCUIElementTypeStaticText[last()]"
    button_open_calender = "//XCUIElementTypeStaticText[@name = '%s']/following-sibling::XCUIElementTypeButton[2]"
    button_date_calender = "//XCUIElementTypeStaticText[contains(@name , '%s')]"
    scroll_view_picker   = "//XCUIElementTypeScrollView"