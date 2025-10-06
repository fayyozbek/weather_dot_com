from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.city_weather_page import CityWeatherPage

class HomePage(BasePage):
    URL = "https://weather.com/"

    SEARCH_INPUT = (By.XPATH, "//*[@id='headerSearch_LocationSearch_input']")
    FIRST_RESULT_BUTTON = (By.XPATH, "//*[contains(@data-testid,'ctaButton')][1]")

    def input_city_name(self, city_name):
        self.type(self.SEARCH_INPUT, city_name)
        return self

    def wait_for_results(self):
        self.wait.until(lambda d: len(d.find_elements(*self.FIRST_RESULT_BUTTON)) > 0)
        return self

    def select_first_result(self):
        self.click(self.FIRST_RESULT_BUTTON)
        return CityWeatherPage(self.driver)
