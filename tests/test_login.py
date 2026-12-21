from selenium.webdriver.common.by import  By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_incorrect_login(driver):
    driver.get("https://www.saucedemo.com/")
    email_field = driver.find_element(By.ID, "user-name")
    password_field = driver.find_element(By.ID, "password")
    button = driver.find_element(By.ID, "login-button")

    email_field.send_keys("wrong@example.com")
    password_field.send_keys("wrongpassword")


    button.click()

    alert = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )

    expected_text = "Epic sadface: Username and password do not match any user in this service"
    assert expected_text in alert.text, f"Неожиданный текст: {alert.text}"
