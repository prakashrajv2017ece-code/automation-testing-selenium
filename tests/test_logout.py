from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.driver_setup import get_driver

URL = "https://opensource-demo.orangehrmlive.com/"

def test_logout():
    driver = get_driver()
    driver.get(URL)
    LoginPage(driver).login("Admin", "admin123")
    DashboardPage(driver).logout()
    assert "login" in driver.current_url.lower()
    driver.quit()
