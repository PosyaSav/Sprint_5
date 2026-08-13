from pages.base_page import BasePage
from locators.register_page_locators import RegisterPageLocators
from utils import Utils
from urls import Urls

class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def register(self, len_password):
        generated_name = Utils.generate_name()
        generated_email = Utils.generate_email()
        generated_password = Utils.generate_password(len_password)
        self.find_element_with_wait(RegisterPageLocators.INPUT_NAME_FIELD).send_keys(generated_name)
        self.find_element_with_wait(RegisterPageLocators.INPUT_EMAIL_FIELD).send_keys(generated_email)
        self.find_element_with_wait(RegisterPageLocators.INPUT_PASSWORD_FIELD).send_keys(generated_password)
        self.click_element_with_wait(RegisterPageLocators.BUTTON_REGISTER)

    def click_on_login_button(self):
        self.click_element_with_wait(RegisterPageLocators.LINK_LOGIN)
    
    def wait_input_error(self):
        elm = self.find_element_with_wait(RegisterPageLocators.PRG_INPUT_ERROR)
        return elm

    def check_url_to_be_login_url(self):
        return self.check_url(Urls.LOGIN_URL)
