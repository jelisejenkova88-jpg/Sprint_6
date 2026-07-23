from selenium.webdriver.common.by import By


class MainPageLocators:
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button") # Куки
    HEADER_ORDER_BUTTON = (By.XPATH, './/button[@class = "Button_Button__ra12g"]') # Верхняя кнопка "Закаать"
    BOTTOM_ORDER_BUTTON = (By.CSS_SELECTOR, '.Button_Middle__1CSJM') # Нижняя кнопка "Заказать"

    SCOOTER_LOGO = (By.CSS_SELECTOR, ".Header_LogoScooter__3lsAR") # Лого Самокат
    YANDEX_LOGO = (By.XPATH, './/a[@href ="//yandex.ru"]') # Лого Яндекс
    