from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы для элементов главной страницы"""
    
    # Кнопка "Вход и регистрация" в шапке сайта
    LOGIN_BUTTON = (By.CSS_SELECTOR, "div[class='header_shell__zlCGj'] button:nth-child(1)")
    
    # Кнопка "Разместить объявление" в шапке сайта
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(),'Разместить объявление')]")
    
    # Аватар пользователя (отображается после авторизации)
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']//*[name()='svg']")
    
    # Имя пользователя рядом с аватаром (отображается после авторизации)
    USER_NAME = (By.XPATH, "//h3[normalize-space()='User.']")
    
    # Кнопка "Выйти" в выпадающем меню пользователя
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выйти')]")


class LoginPageLocators:
    """Локаторы для элементов страницы входа/регистрации"""
    
    # Кнопка "Нет аккаунта" на форме входа
    NO_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "div[class='popUp_buttonRow__+W8JD'] button[type='button']")
    
    # Поле ввода email на формах входа и регистрации
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='Введите Email']")
    
    # Поле ввода пароля на форме регистрации
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='Пароль']")
    
    # Поле повторного ввода пароля на форме регистрации
    REPEAT_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='Повторите пароль']")
    
    # Кнопка "Создать аккаунт" на форме регистрации
    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "div[class='popUp_buttonRow__+W8JD'] button[type='submit']")
    
    # Кнопка "Войти" на форме входа
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]")

    # Сообщение об ошибке (появляется при невалидных данных)
    ERROR_MESSAGE = (By.CSS_SELECTOR, "body > div:nth-child(2) > div:nth-child(1) > div:nth-child(2) > div:nth-child(6) > form:nth-child(1) > div:nth-child(2) > div:nth-child(1) > span:nth-child(2)")
    
    # Поле "Почта" формы с ошибкой (подсвечиваются красным при ошибке)
    ERROR_FIELD = (By.CLASS_NAME, "input_inputError__fLUP9")


class AdvertisementPageLocators:
    """Локаторы для элементов страницы создания объявления"""
    
    # Поле "Название" объявления
    TITLE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Название']")
    
    # Поле "Описание товара"
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "textarea[placeholder='Описание товара']")
    
    # Поле "Стоимость"
    PRICE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Стоимость']")
    
    # Выпадающий список "Категория"
    CATEGORY_DROPDOWN = (By.CSS_SELECTOR, "div[class='createListing_inputRow__fmwXw'] div[class='dropDownMenu_input__itKtw'] button[type='button']")
    
    # Выпадающий список "Город"
    CITY_DROPDOWN = (By.CSS_SELECTOR, "body > div:nth-child(2) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > form:nth-child(2) > div:nth-child(4) > div:nth-child(1) > button:nth-child(2) > svg:nth-child(1) > path:nth-child(1)")
    
    # Радиокнопка "Новый" в разделе "Состояние товара"
    CONDITION_RADIO_NEW = (By.XPATH, "//label[contains(text(),'Новый')]")
    
    # Радиокнопка "Б/У" в разделе "Состояние товара"
    CONDITION_RADIO_USED = (By.XPATH, "//label[contains(text(),'Б/У')]")
    
    # Кнопка "Опубликовать" объявление
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(),'Опубликовать')]")
    
    # Модальное окно с текстом "Чтобы разместить объявление, авторизуйтесь"
    AUTH_MODAL = (By.XPATH, "//form[@class='popUp_shell__LuyqR']")
    
    # Секция "Мои объявления" в профиле пользователя
    MY_ADS_SECTION = (By.XPATH, "//h1[contains(text(),'Мои объявления')]")
    
    # Элемент объявления в списке "Мои объявления"
    AD_ITEM = (By.CLASS_NAME, "card")