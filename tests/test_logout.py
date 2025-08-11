from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.board_locators import MainPageLocators, LoginPageLocators


class TestLogout:
    def test_successful_logout(self, driver):
        # Логинимся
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
        
        # Выходим
        logout_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGOUT_BUTTON)
        )
        logout_button.click()
        
        # Проверяем, что кнопка входа снова отображается
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)
        )
        assert login_button.is_displayed()
        
        # Проверяем, что аватар исчез
        avatars = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.USER_AVATAR)
        )
        assert not avatars.is_displayed()