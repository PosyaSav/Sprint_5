from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators
from urls import Urls

class HomePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_on_account_button(self):
        self.click_element_with_wait(HomePageLocators.ACCOUNT_BUTTON)

    def click_on_link_lk(self):
        self.click_element_with_wait(HomePageLocators.LINK_LK)

    def follow_sections_buns(self):
        self.click_element_with_wait(HomePageLocators.SPAN_TOPPINGS)        
        self.text_not_present(HomePageLocators.CSS_SEL, 'Булки')
        self.click_element_with_wait(HomePageLocators.SPAN_BUNS)
        self.text_present(HomePageLocators.CSS_SEL, 'Булки')
        elm = self.find_element_with_wait(HomePageLocators.CSS_SEL)
        return elm

    def follow_sections_sauces(self):
        self.click_element_with_wait(HomePageLocators.SPAN_SAUCES)
        self.text_present(HomePageLocators.CSS_SEL, 'Соусы')
        self.text_not_present(HomePageLocators.CSS_SEL, 'Булки')
        elm = self.find_element_with_wait(HomePageLocators.CSS_SEL)
        return elm

    def follow_sections_toppings(self):
        self.click_element_with_wait(HomePageLocators.SPAN_TOPPINGS)
        self.text_present(HomePageLocators.CSS_SEL, 'Начинки')
        self.text_not_present(HomePageLocators.CSS_SEL, 'Булки')
        elm = self.find_element_with_wait(HomePageLocators.CSS_SEL)
        return elm

    def check_url_to_be_login_url(self):
        return self.check_url(Urls.LOGIN_URL)
