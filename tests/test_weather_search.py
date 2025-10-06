import pytest
from selenium import webdriver
from pages.home_page import HomePage

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_search_city_temperature(driver):
    city_page = (
        HomePage(driver)
        .open()
        .input_city_name("Seattle")
        .wait_for_results()
        .select_first_result()
    )

    assert city_page.is_temperature_displayed(), "❌ Temperature element not found"
