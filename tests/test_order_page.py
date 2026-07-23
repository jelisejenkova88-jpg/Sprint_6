import pytest
import allure

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.order_locators import OrderPageLocators
from locators.main_locators import MainPageLocators
from url import MAIN_URL, ORDER_URL, DZEN_URL
from pages.base_page import BasePage
from pages.order_page import OrderPage


class TestOrderPage:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()


    @pytest.mark.parametrize("name,surname,address,station_name,phone_number,date_str, days_text, color_name, comment_text",
                             [("Анна", "Смирнова", "пр. Мира, 10", "Проспект Мира", "89999999999", "30.07.2026", "семеро суток", "чёрный жемчуг", "Позвонить перед приездом"),
                              ("Иван", "Сидоров", "ул. Ленинский проспект, 25", "Тропарёво", "89991110000", "15.08.2026", "сутки", "серая безысходность", "Не звонить и не писать")])
    @allure.title("Проверка навигации: клик по верхней кнопки 'Заказать' и клик по логотипу 'Самокат'")
    @allure.description("При успешном оформлении заказа проверяет:\n"
    "1. Доступность верхней кнопки 'Заказать' для новых заказов.\n"
    "2. Корректность перехода на главную страницу при клике на логотип 'Самокат'.")
    def test_order_via_top_button_and_logo_samokat(self, name, surname, address, station_name, phone_number, date_str, days_text, color_name, comment_text):
        order_page = OrderPage(self.driver)
        order_page.open()
        order_page.accept_cookies()
        order_page.open_from_main_page(MainPageLocators.HEADER_ORDER_BUTTON)
        order_page.fill_first_order_form(name, surname, address, station_name, phone_number)
        order_page.click_element(OrderPageLocators.SUBMIT_BUTTON)
        order_page.fill_second_order_form(date_str, days_text, color_name, comment_text)
        order_page.click_element(OrderPageLocators.ORDER_BUTTON_IN_FORM)
        order_page.complete_order_confirmation()
        order_page.click_element(OrderPageLocators.ORDER_STATUS_BUTTON)
        order_page._wait_for_element_to_be_clickable(MainPageLocators.SCOOTER_LOGO)
        order_page.click_element(MainPageLocators.SCOOTER_LOGO)

        assert order_page.is_on_main_page(MAIN_URL)


    @pytest.mark.parametrize("name,surname,address,station_name,phone_number,date_str, days_text, color_name, comment_text",
                             [("Петр", "Петров", "ул. Профсоюзная, 58", "Профсоюзная", "89995555555", "31.07.2026", "четверо суток", "чёрный жемчуг", "Привезти вечером"),
                              ("Семён", "Семёнов", "ул. Островитяного, 66", "Калужская", "89992222222", "22.08.2026", "двое суток", "серая безысходность", "")])
    @allure.title("Проверка навигации: клик по нижней кнопки 'Заказать' и клик по логотипу 'Яндекс'")
    @allure.description("При успешном оформлении заказа проверяет:\n"
    "1. Доступность нижней кнопки 'Заказать' для новых заказов.\n"
    "2. Корректность перехода на страницу Дзена при клике на логотип 'Яндекс'.")
    def test_order_via_bottom_button_and_logo_yandex(self, name, surname, address, station_name, phone_number, date_str, days_text, color_name, comment_text):
        order_page = OrderPage(self.driver)
        order_page.open()
        order_page.accept_cookies()
        order_page.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        order_page.click_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        order_page.fill_first_order_form(name, surname, address, station_name, phone_number)
        order_page.click_element(OrderPageLocators.SUBMIT_BUTTON)
        order_page.fill_second_order_form(date_str, days_text, color_name, comment_text)
        order_page.click_element(OrderPageLocators.ORDER_BUTTON_IN_FORM)
        order_page.complete_order_confirmation()
        order_page.click_element(OrderPageLocators.ORDER_STATUS_BUTTON)
        order_page._wait_for_element_to_be_clickable(MainPageLocators.YANDEX_LOGO)
        order_page.click_element(MainPageLocators.YANDEX_LOGO)
        
        wait = WebDriverWait(self.driver, 15)
        wait.until(lambda d: len(d.window_handles) > 1, message= "После клика по логотипу не появилась новая вкладка")
        self.driver.switch_to.window(self.driver.window_handles[-1])
        wait.until(lambda d: "dzen.ru" in d.current_url, message = "Не встречается 'dzen.ru' в названии URL")

        assert "dzen.ru" in self.driver.current_url

    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 
