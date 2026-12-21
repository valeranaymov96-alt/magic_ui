from selenium.webdriver.common.by import  By

user_name = (By.ID, "user-name")
password_name = (By.ID, "password")
login_button = (By.ID, "login-button")
error = (By.CSS_SELECTOR, "[data-test='error']")