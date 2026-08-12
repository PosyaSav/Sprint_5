

from locators.account_profile_page_locators import AccProfPageLocators
from pages.base_page import BasePage


class AccProfPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def click_on_logout_button(self):

        self.click_element_with_wait(AccProfPageLocators.BUTTON_LOGOUT)
