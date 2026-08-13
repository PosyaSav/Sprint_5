from locators.account_profile_page_locators import AccProfPageLocators
from pages.base_page import BasePage
from urls import Urls


class AccProfPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def click_on_logout_button(self):

        self.click_element_with_wait(AccProfPageLocators.BUTTON_LOGOUT)

    def check_url_to_be_login_url(self):
        return self.check_url(Urls.LOGIN_URL)
