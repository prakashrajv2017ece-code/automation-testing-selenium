from selenium.webdriver.common.by import By

class AddEmployeePage:
    def __init__(self, driver):
        self.driver = driver

    pim_menu = (By.LINK_TEXT, "PIM")
    add_button = (By.XPATH, "//button[contains(.,'Add')]")
    first_name_input = (By.NAME, "firstName")
    last_name_input = (By.NAME, "lastName")
    save_button = (By.XPATH, "//button[@type='submit']")
    success_msg = (By.XPATH, "//h6[text()='Personal Details']")

    def add_employee(self, first_name, last_name):
        self.driver.find_element(*self.pim_menu).click()
        self.driver.find_element(*self.add_button).click()
        self.driver.find_element(*self.first_name_input).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.save_button).click()

    def get_success_message(self):
        return self.driver.find_element(*self.success_msg).text
