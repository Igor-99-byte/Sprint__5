from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from locators.board_locators import MainPageLocators, LoginPageLocators, AdvertisementPageLocators


class TestAdvertisement:
    def test_unauthorized_create_ad(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        create_ad_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)
        )
        create_ad_button.click()
        
        auth_modal = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AdvertisementPageLocators.AUTH_MODAL)
        )
        assert auth_modal.is_displayed()

    def test_authorized_create_ad(self, driver):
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

        # Создаем объявление
        create_ad_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)
        )
        create_ad_button.click()
        
        title_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AdvertisementPageLocators.TITLE_INPUT)
        )
        title_input.send_keys("Тестовое объявление")
        
        description_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AdvertisementPageLocators.DESCRIPTION_INPUT)
        )
        description_input.send_keys("Описание тестового объявления")
        
        price_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AdvertisementPageLocators.PRICE_INPUT)
        )
        price_input.send_keys("1000")
        
        category_dropdown = Select(driver.find_element(AdvertisementPageLocators.CATEGORY_DROPDOWN))
        category_dropdown.select_by_visible_text("Авто")
        
        city_dropdown = Select(driver.find_element(AdvertisementPageLocators.CITY_DROPDOWN))
        city_dropdown.select_by_visible_text("Москва")
        
        condition_radio = driver.find_element(AdvertisementPageLocators.CONDITION_RADIO_NEW)
        condition_radio.click()
        
        publish_button = driver.find_element(AdvertisementPageLocators.PUBLISH_BUTTON)
        publish_button.click()
        
        # Переходим в профиль и проверяем объявление
        my_ads_section = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AdvertisementPageLocators.MY_ADS_SECTION)
        )
        assert my_ads_section.is_displayed()
        
        ad_items = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AdvertisementPageLocators.AD_ITEM)
        )
        assert len(ad_items) > 0