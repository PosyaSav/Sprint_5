from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.register_page import RegisterPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from urls import Urls

correct_len_password = 6

class TestRegisterPageSuccessfulRegistration:
    def test_successful_registration(self, driver):
        home_page = HomePage(driver)
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)
        home_page.click_on_account_button()
        login_page.click_on_registration_button()
        register_page.register(correct_len_password)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.LOGIN_URL))
        assert driver.current_url == Urls.LOGIN_URL
