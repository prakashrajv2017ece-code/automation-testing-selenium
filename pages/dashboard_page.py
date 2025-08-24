from selenium.webdriver.common.by import By

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver

    profile_dropdown = (By.CLASS_NAME, "oxd-userdropdown-tab")
    logout_link = (By.LINK_TEXT, "Logout")

    def logout(self):
        self.driver.find_element(*self.profile_dropdown).click()
        self.driver.find_element(*self.logout_link).click()
