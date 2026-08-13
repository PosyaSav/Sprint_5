from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Data
from pages.forgot_password_page import ForgotPasswordPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from urls import Urls

class TestHomePageLoginByLoginButtons:
    def test_home_page_login_by_button_login(self, driver):   #   вход по кнопке «Войти в аккаунт» на главной,
        home_page = HomePage(driver)
        login_page = LoginPage(driver)      
        home_page.click_on_account_button()
        login_page.login(Data.NAME_LOGIN, Data.PASSWORD_LOGIN)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.HOME_URL))
        assert driver.current_url == Urls.HOME_URL

    def test_home_page_login_by_button_lk(self, driver):    #   вход через кнопку «Личный кабинет»,
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        home_page.click_on_link_lk()
        login_page.login(Data.NAME_LOGIN, Data.PASSWORD_LOGIN)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.HOME_URL))
        assert driver.current_url == Urls.HOME_URL

    def test_register_page_login_by_button_login(self, driver): #   вход через кнопку в форме регистрации,
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        register_page = RegisterPage(driver)
        home_page.click_on_account_button()
        login_page.click_on_registration_button()
        register_page.click_on_login_button()
        login_page.login(Data.NAME_LOGIN, Data.PASSWORD_LOGIN)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.HOME_URL))
        assert driver.current_url == Urls.HOME_URL

        

    def test_forgot_password_page_login_by_button_login(self, driver):  #   вход через кнопку в форме восстановления пароля.
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        forgot_password_page = ForgotPasswordPage(driver)
        home_page.click_on_account_button()
        login_page.click_on_forgot_password_button()
        forgot_password_page.click_on_login_button()
        login_page.login(Data.NAME_LOGIN, Data.PASSWORD_LOGIN)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.HOME_URL))
        assert driver.current_url == Urls.HOME_URL
    
