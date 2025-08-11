from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.board_locators import MainPageLocators, LoginPageLocators


class TestLogin:
    def test_successful_login(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)
        )
        login_button.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
        )
        email_input.send_keys("testirovanie55@mail.ru")
        
        password_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT)
        )
        password_input.send_keys("12345678")
        
        submit_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        submit_button.click()
        
        avatar = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.USER_AVATAR)
        )
        assert avatar.is_displayed()
        
        username = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.USER_NAME)
        )
        assert username.text == "User."