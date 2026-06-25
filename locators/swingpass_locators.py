class SwingpassLocators:
    # Header / Navigation
    swing_pass_title = "//XCUIElementTypeOther[@name='Swing Pass']"
    country_button = "//XCUIElementTypeImage[@name='ID']"

    # Main Content
    the_one_true_text = "//XCUIElementTypeStaticText[@name='The one true ultimate golf membership']"
    subscribe_text = "//XCUIElementTypeStaticText[@name='Subscribe to Swing pass and gain access to not only super special promos on driving range and golf courses, but other great benefits as well!']"
    exclusive_promos_text = "//XCUIElementTypeStaticText[contains(@name,'Exclusive promos only for')]"


    # See All Buttons
    see_all_exclusive_promos_button = "//XCUIElementTypeButton[@name='See all exclusive promos']"
    see_all_cashbacks_button = "//XCUIElementTypeButton[@name='See all cashbacks']"


    # FAQs
    faq_title = "//XCUIElementTypeStaticText[@name='FAQs about Swing Pass']"
    # Footer
    have_questions_text = "//XCUIElementTypeStaticText[@name='Have any other questions? ']"
    contact_us_link = "//XCUIElementTypeLink[@name='Contact us here.']"

    # CTA Button
    join_swing_pass_button = "//XCUIElementTypeButton[@name='Join Swing Pass']"
    
    
    # Payment Page
    how_would_you_like_to_pay_text = "//XCUIElementTypeStaticText[@name='How would you like to pay for your Swing Pass membership?']"

    # Payment Options
    digitally_on_the_app_option = "//XCUIElementTypeOther[contains(@name,'Digitally on the app')]"
    manually_transfer_option = "//XCUIElementTypeOther[contains(@name,'Manually transfer to us')]"
    button_close_dialog_payment_swing_pass = "//XCUIElementTypeOther[contains(@name,'Manually transfer to us')]/parent::XCUIElementTypeOther/following-sibling::XCUIElementTypeButton"
    
    
    # Header
    join_swing_pass_header = "//XCUIElementTypeOther[@name='Join Swing Pass']"
    back_button = "//XCUIElementTypeOther[@name='Join Swing Pass']/preceding-sibling::XCUIElementTypeButton"

    # Select Billing Section
    select_billing_text = "//XCUIElementTypeStaticText[@name='Select billing']"

    # Billing Options (using contains for \n)
    billing_1_month_most_popular = "//XCUIElementTypeOther[contains(@name, 'MOST POPULAR!')]"

    # Radio Buttons (using sibling/preceding)
    billing_option_radio_button = "//XCUIElementTypeOther[contains(@name, '%s')]//following-sibling::XCUIElementTypeButton"

    # Billing Method Section
    billing_method_text = "//XCUIElementTypeStaticText[@name='Billing method']"

    # Promo Code
    swing_pass_promo_code = "//XCUIElementTypeImage[@name='Swing Pass promo code']"
    add_promo_code_button = "//XCUIElementTypeImage[@name='Swing Pass promo code']/following-sibling::XCUIElementTypeButton[@name='Add']"

    # Select Billing Method
    select_billing_method = "//XCUIElementTypeImage[@name='Select billing method']"
    select_billing_method_button = "//XCUIElementTypeImage[@name='Select billing method']/following-sibling::XCUIElementTypeButton[@name='Select']"

    # Terms & Conditions
    terms_toggle = "//XCUIElementTypeSwitch"
    i_have_read_text = "//XCUIElementTypeStaticText[@name='I have read and agreed to ']"
    terms_and_conditions_link = "//XCUIElementTypeLink[contains(@name,'terms & conditions')]"

    # Slide to Confirm
    slide_to_confirm = "//XCUIElementTypeOther[@name='Slide to confirm']"

    # Promo Code Bottom Sheet
    promo_code_title_text = "//XCUIElementTypeStaticText[@name='Swing Pass promo code']"
    promo_code_close_button = "//XCUIElementTypeStaticText[@name='Swing Pass promo code']/preceding-sibling::XCUIElementTypeButton"
    promo_code_text_field = "//XCUIElementTypeButton[@name='Add Swing Pass promo code']/preceding-sibling::XCUIElementTypeTextField"
    add_promo_code_submit_button = "//XCUIElementTypeButton[@name='Add Swing Pass promo code']"