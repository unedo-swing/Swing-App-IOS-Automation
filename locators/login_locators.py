class LoginLocators:
    button_country_code = "//XCUIElementTypeOther[@name = 'Country']"
    input_country_code = "//XCUIElementTypeOther[@name = 'Search country code']/following-sibling::XCUIElementTypeTextField"
    label_country_code = "//XCUIElementTypeStaticText[contains(@name, '%s')]"
    input_phone_number = "//XCUIElementTypeTextField[contains(@name, 'Phone Number')]"
    button_continue = "//XCUIElementTypeButton[@name = 'Continue']"
    button_verification_sms = "//XCUIElementTypeImage[contains(@name, 'SMS')]"
    button_verification_whatsapp = "//XCUIElementTypeImage[contains(@name, 'WhatsApp')]"
    input_verification_code = "//XCUIElementTypeTextField"
    
    
