import time
import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.board_locators import MainPageLocators, LoginPageLocators


def generate_email():
    return f"test_{''.join(random.choices(string.ascii_lowercase, k=6))}_{int(time.time())}@example.com"


class TestRegistration:
    def test_successful_registration(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        # Нажать кнопку "Вход и регистрация"
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)
        )
        login_button.click()
        
        # Нажать кнопку "Нет аккаунта"
        no_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LoginPageLocators.NO_ACCOUNT_BUTTON)
        )
        no_account_button.click()

        # Заполнить форму регистрации
        email_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
        )
        email_input.send_keys(generate_email())
        
        password_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))
        password_input.send_keys("Test1234")
        
        repeat_password_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.REPEAT_PASSWORD_INPUT))
        repeat_password_input.send_keys("Test1234")
        
        # Нажать кнопку "Создать аккаунт"
        create_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.CREATE_ACCOUNT_BUTTON))
        create_button.click()
        
        # Проверки
        avatar = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.USER_AVATAR)
        )
        assert avatar.is_displayed()
        
        username = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.USER_NAME))
        assert username.text == "User."

    def test_invalid_email_registration(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)
        )
        login_button.click()
        
        no_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LoginPageLocators.NO_ACCOUNT_BUTTON)
        )
        no_account_button.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
        )
        email_input.send_keys("invalid_email")
        
        create_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.CREATE_ACCOUNT_BUTTON)
            )
        create_button.click()
        
        error_fields = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(LoginPageLocators.ERROR_FIELD)
        )
        assert len(error_fields) >= 3

        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.ERROR_MESSAGE)
        )
        assert error_message == "Ошибка"

    def test_existing_user_registration(self, driver):
        existing_email = "testirovanie55@mail.ru"
        
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)
        )
        login_button.click()
        
        no_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LoginPageLocators.NO_ACCOUNT_BUTTON)
        )
        no_account_button.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
        )
        email_input.send_keys(existing_email)
        
        password_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT)
        )
        password_input.send_keys("12345678")
        
        repeat_password_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.REPEAT_PASSWORD_INPUT)
        )
        repeat_password_input.send_keys("12345678")
        
        create_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.CREATE_ACCOUNT_BUTTON)
        )
        create_button.click()
        
        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.ERROR_MESSAGE)
        )
        assert error_message.is_displayed()
        
        error_fields = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(LoginPageLocators.ERROR_FIELD)
        )
        assert len(error_fields) >= 3