from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.locators import login_locators

class CustomerLogin(BasePage):

    base_url = "https://www.saucedemo.com/"

    def fill_login_form(self, login, password):
        email_field = self.find(login_locators.user_name)
        password_field = self.find(login_locators.password_name)
        button = self.find(login_locators.login_button)

        email_field.send_keys(login)
        password_field.send_keys(password)
        button.click()

    def check_error_alert_text_is(self, text):
        alert = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(login_locators.error)
        )

        expected_text = text
        assert expected_text in alert.text, f"Неожиданный текст: {alert.text}"