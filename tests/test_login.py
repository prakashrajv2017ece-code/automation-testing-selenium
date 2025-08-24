import pytest
from pages.login_page import LoginPage
from utils.driver_setup import get_driver

URL = "https://opensource-demo.orangehrmlive.com/"

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

def test_valid_login(driver):
    login = LoginPage(driver)
    login.open_url(URL)
    login.login("Admin", "admin123")
    assert "dashboard" in driver.current_url.lower()

def test_invalid_login(driver):
    login = LoginPage(driver)
    login.open_url(URL)
    login.login("wrong", "wrong")
    assert "Invalid credentials" in login.get_error_message()
