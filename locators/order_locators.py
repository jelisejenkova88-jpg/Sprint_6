from selenium.webdriver.common.by import By


class OrderPageLocators:
    ORDER_FORM = (By.CSS_SELECTOR, ".Order_Form__17u6u") # Форма заказа
    NAME_FIELD = (By.XPATH, './/input[contains(@placeholder, "Имя")]') # Поле "Имя"
    SURNAME_FIELD = (By.XPATH, './/input[contains(@placeholder, "Фамилия")]') # Поле "Фамилия"
    ADDRESS_FIELD = (By.XPATH, './/input[contains(@placeholder, "Адрес")]') # Поле "Адрес"
    METRO_STATION_FIELD = (By.XPATH, './/input[contains(@placeholder, "метро")]') # Поле "Станция метро"
    METRO_OPTIONS = (By.XPATH, './/input[contains(@placeholder, "метро")]/ancestor::div//ul') # Список станций
    PHONE_NUMBER_FIELD = (By.XPATH, "/html/body/div/div/div[2]/div[2]/div[5]/input") # Поле "Телефон"
    SUBMIT_BUTTON = (By.CSS_SELECTOR, ".Button_Button__ra12g.Button_Middle__1CSJM") # Кнопка "Далее"

    DATE_FIELD = (By.XPATH, './/input[@placeholder="* Когда привезти самокат"]') # Поле "Дата"
    RENTAL_PERIOD_FIELD = (By.CSS_SELECTOR, ".Dropdown-placeholder") # Срок аренды
    DAYS_OPTIONS = (By.CSS_SELECTOR, ".Dropdown-menu") # Список срока аренды
    COLOR_BLACK = (By.ID, "black") # Кнопка - черный цвет
    COLOR_GREY = (By.ID, "grey") # Кнопка - серый цвет
    ORDER_COMMENT = (By.XPATH,'.//input[@placeholder="Комментарий для курьера"]') # Поле "Комментарий"
    ORDER_BUTTON_IN_FORM = (By.XPATH, './/button[@class="Button_Button__ra12g Button_Middle__1CSJM"]') # Кнопка "Заказать" в форме заказа

    YES_BUTTON = (By.XPATH, './/button[contains(text(), "Да")]') # Кнопка "Да"
    SUCCESS_ORDER_MESSAGE = (By.CSS_SELECTOR, ".Order_ModalHeader__3FDaJ") # Сообщение об успешном оформлении заказа

    ORDER_STATUS_BUTTON = (By.XPATH, './/button[text() = "Посмотреть статус"]') # Кнопка "Посмотреть статус"

