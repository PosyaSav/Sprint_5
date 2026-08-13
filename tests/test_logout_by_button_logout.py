from data import Data
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.account_profile_page import AccProfPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from urls import Urls

class TestAccProfPageLogoutByButtonLogout:
    def test_account_profile_page_logout_by_button_logout(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        acc_prof_page = AccProfPage(driver)
        home_page.click_on_link_lk()
        login_page.login(Data.NAME_LOGIN, Data.PASSWORD_LOGIN)
        home_page.click_on_link_lk()
        acc_prof_page.click_on_logout_button()
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.LOGIN_URL))
        assert driver.current_url == Urls.LOGIN_URL
