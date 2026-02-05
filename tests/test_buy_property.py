
import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from utils.excel_reader import get_test_data
from utils.logger import get_logger

logger = get_logger()
test_data = get_test_data("C:\\Users\\Dell\\Downloads\\nobroker_framework_v2\\testdata\\search_data.xlsx", "Sheet1")

@pytest.mark.parametrize("locality,bhk", test_data)
def test_buy_property_flow(driver, locality, bhk):
    logger.info("Launching NoBroker")
    driver.get("https://www.nobroker.in/")

    home = HomePage(driver)
    results = SearchResultsPage(driver)

    home.click_buy()
    home.select_city()
    home.click_search()

    results.select_full_house()
    results.enter_locality(locality)
    results.click_search()

    results.select_bhk()
    results.adjust_budget_slider()
    results.select_property_status()
    results.select_furnishing()
    results.select_property_type()
    results.select_room_type()
