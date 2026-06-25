class AvailablePromoLocators:
    input_search_promos = "Search promo codes"
    button_apply_promo = '(//XCUIElementTypeImage[contains(@name,"%s")]/following-sibling::XCUIElementTypeButton[@name="Apply"])[1]'
    button_add_a_promo_code = "Add a promo code"
    input_promo_code = "//XCUIElementTypeTextField"
    button_add_promo_code = "Add Promo code"
    button_remove_promo = "//XCUIElementTypeButton[@name='Remove promo']"
    button_arrow_back = "//XCUIElementTypeOther[@name='Available promos']/preceding-sibling::XCUIElementTypeButton"
