from selenium.webdriver.common.by import  By
from pages.base_page import BasePage

from pages.locators import page_locators

class SalePage(BasePage):

    base_url = "https://www.saucedemo.com/"

    def check_page_header_title_is(self, text):
        header_title = self.find(page_locators.login_logo)
        assert header_title.text == text