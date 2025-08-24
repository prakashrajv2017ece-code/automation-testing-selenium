from pages.login_page import LoginPage
from pages.add_employee_page import AddEmployeePage
from utils.driver_setup import get_driver

URL = "https://opensource-demo.orangehrmlive.com/"

def test_add_employee():
    driver = get_driver()
    driver.get(URL)
    LoginPage(driver).login("Admin", "admin123")
    add_emp = AddEmployeePage(driver)
    add_emp.add_employee("John", "Doe")
    assert add_emp.get_success_message() == "Personal Details"
    driver.quit()
