from pages.login_page import LoginPage
from pages.add_employee_page import AddEmployeePage
from pages.search_page import SearchPage
from utils.driver_setup import get_driver
import time

URL = "https://opensource-demo.orangehrmlive.com/"
import pytest

def test_search_employee():
    driver = get_driver()
    driver.get(URL)

    LoginPage(driver).login("Admin", "admin123")

    unique_name = "John" # + str(int(time.time()))
    add_emp = AddEmployeePage(driver)
    add_emp.add_employee(unique_name, "Doe")

    time.sleep(3)

    search = SearchPage(driver)
    search.search_employee(unique_name)

    result = search.get_result()

    try:
        assert unique_name in result, f"Expected {unique_name} but got {result}"
    except AssertionError as e:
        pytest.fail(f"Search validation failed: {str(e)}", pytrace=False)
