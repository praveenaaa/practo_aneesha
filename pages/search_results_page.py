
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from utils.wait_utils import wait_clickable, wait_present

class SearchResultsPage:
    FULL_HOUSE = (By.XPATH, "//label[normalize-space()='Full House']")
    LOCALITY_INPUT = (By.ID, "listPageSearchLocality")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(@class, 'prop-search-button')]")
    BHK_TYPE = (By.XPATH, "//div[@name='appartment2BHK']")
    MONEY_SLIDER = (By.XPATH, "//div[contains(@class,'rc-slider-handle-2')]")
    PROPERTY_STATUS = (By.ID, 'prop_status_1')
    FURNISHED_TYPE = (By.ID, 'furnishingSemi')
    PROPERTY_TYPE = (By.ID, 'apartment')
    ROOM_TYPE = (By.ID, 'roomType')

    def __init__(self, driver):
        self.driver = driver

    def select_full_house(self):
        wait_clickable(self.driver, self.FULL_HOUSE).click()

    def enter_locality(self, locality):
        field = wait_present(self.driver, self.LOCALITY_INPUT)
        field.send_keys(locality)
        field.send_keys(Keys.ARROW_DOWN)
        field.send_keys(Keys.ENTER)

    def click_search(self):
        wait_clickable(self.driver, self.SEARCH_BUTTON).click()

    def select_bhk(self):
        element = wait_clickable(self.driver, self.BHK_TYPE)
        element.click()
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def adjust_budget_slider(self):
        slider = wait_present(self.driver, self.MONEY_SLIDER)
        ActionChains(self.driver).click_and_hold(slider).move_by_offset(-80,0).release().perform()

    def select_property_status(self):
        wait_clickable(self.driver, self.PROPERTY_STATUS).click()

    def select_furnishing(self):
        wait_clickable(self.driver, self.FURNISHED_TYPE).click()

    def select_property_type(self):
        element = wait_clickable(self.driver, self.PROPERTY_TYPE)
        element.click()
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def select_room_type(self):
        wait_clickable(self.driver, self.ROOM_TYPE).click()
