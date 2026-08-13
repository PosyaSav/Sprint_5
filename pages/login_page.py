from pages.base_page import BasePage  # pages
from locators.login_page_locators import LoginPageLocators
from urls import Urls

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def login(self, login_name, password):
        self.find_element_with_wait(LoginPageLocators.INPUT_NAME_FIELD).send_keys(login_name)
        self.find_element_with_wait(LoginPageLocators.INPUT_PASSWORD_FIELD).send_keys(password)
        self.click_on_login_button()
        

    def click_on_login_button(self):
        self.click_element_with_wait(LoginPageLocators.BUTTON_LOGIN)

    def click_on_registration_button(self):
        self.click_element_with_wait(LoginPageLocators.LINK_REGISTRATION)

    def click_on_forgot_password_button(self):
        self.click_element_with_wait(LoginPageLocators.LINK_FORGOT_PASSWORD)

    def click_on_back_home_button(self):
        self.click_element_with_wait(LoginPageLocators.LINK_BACK_HOME)

    def click_on_back_home_logo(self):
        self.click_element_with_wait(LoginPageLocators.LOGO_LINK_BACK_HOME)

    def check_url_to_be_home_url(self):
        return self.check_url(Urls.HOME_URL)
