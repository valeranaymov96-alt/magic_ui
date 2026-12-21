from selenium.webdriver.remote.webdriver import WebDriver

class BasePage:

    base_url = ""

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open_page(self):
        self.driver.get(self.base_url)

    def find(self, locator):
        return self.driver.find_element(*locator)