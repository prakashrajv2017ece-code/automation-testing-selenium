import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.search_box = (By.XPATH, "//label[text()='Employee Name']/../following-sibling::div//input")
        self.search_button = (By.XPATH, "//button[normalize-space()='Search']")
        self.result_text = (By.XPATH, "//div[@class='oxd-table-card']//div[2]")  # Employee Name column

    def search_employee(self, name):
        # Wait for search input to be visible
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.search_box)
        )

        # Clear input and enter employee name
        search_input = self.driver.find_element(*self.search_box)
        search_input.clear()
        search_input.send_keys(name)

        # Click search button
        WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(self.search_button)
        ).click()

        # Wait for results table to refresh
        time.sleep(2)

    def get_result(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.result_text)
        )
        return element.text
