
from selenium.webdriver.common.by import By
from utils.wait_utils import wait_clickable

class HomePage:
    BUY_BUTTON = (By.XPATH, '//*[@id="app"]/div/div/div[2]/div[3]/div[1]')
    CITY_INPUT = (By.ID, "searchCity")
    HYDERABAD_OPTION = (By.XPATH, "//div[contains(@class,'nb-select__option') and normalize-space()='Hyderabad']")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(@class, 'prop-search-button')]")

    def __init__(self, driver):
        self.driver = driver

    def click_buy(self):
        wait_clickable(self.driver, self.BUY_BUTTON).click()

    def select_city(self):
        wait_clickable(self.driver, self.CITY_INPUT).click()
        self.driver.execute_script("arguments[0].click();",
            wait_clickable(self.driver, self.HYDERABAD_OPTION))

    def click_search(self):
        wait_clickable(self.driver, self.SEARCH_BUTTON).click()
