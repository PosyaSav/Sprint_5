from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocator

class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_on_login_button(self):
        self.click_element_with_wait(ForgotPasswordPageLocator.LINK_LOGIN)
