from pages.customer_login import CustomerLogin

def test_incorrect_login(driver):

    login_page = CustomerLogin(driver)
    login_page.open_page()
    login_page.fill_login_form("wrong@example.com", "wrongpassword")

    login_page.check_error_alert_text_is("Epic sadface: Username and password do not match any user in this service")

