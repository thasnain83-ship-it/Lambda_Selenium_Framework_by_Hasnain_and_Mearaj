import pytest
from selenium import webdriver
from pytest import fixture

@fixture
def setup(browser):
    if browser == "Chrome":
        driver = webdriver.Chrome()
        print("Launching Chrome...")
    elif browser == "Firefox":
        driver = webdriver.Firefox()
        print("Launching Firefox...")
    elif browser == "Edge":
        driver = webdriver.Edge()
        print("Launching Edge...")
    else:
        driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.close()

@fixture
def browser(request):
    return request.config.getoption("--browser")

def pytest_addoption(parser):
    parser.addoption("--browser")



