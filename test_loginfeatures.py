import pytest
from selenium import webdriver
from hrmpages.loginpage import LoginPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get("https://www.saucedemo.com/")
    yield driver


def test_valid_login(driver):
    login = LoginPage(driver)

    login.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url.lower()

    driver.quit()