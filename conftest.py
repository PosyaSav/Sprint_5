import pytest
from selenium import webdriver
from urls import Urls

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.get(Urls.BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture
def name_login():
    return 'pgumerova@ya.ru'

@pytest.fixture
def password_login():
    return '111111'