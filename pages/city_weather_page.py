from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CityWeatherPage(BasePage):
    TEMPERATURE_VALUE = (By.XPATH, "//span[@data-testid='TemperatureValue']")

    def is_temperature_displayed(self):
        return self.is_visible(self.TEMPERATURE_VALUE)

    @property
    def temperature_text(self):
        return self.find(self.TEMPERATURE_VALUE).text
