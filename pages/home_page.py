from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_on_account_button(self):
        self.click_element_with_wait(HomePageLocators.ACCOUNT_BUTTON)

    def click_on_link_lk(self):
        self.click_element_with_wait(HomePageLocators.LINK_LK)

    def follow_sections_buns(self):
        self.click_element_with_wait(HomePageLocators.SPAN_TOPPINGS)
        WebDriverWait(self.driver, 10).until_not(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Булки'))
        self.click_element_with_wait(HomePageLocators.SPAN_BUNS)
        WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Булки'))
        elm = self.find_element_with_wait(HomePageLocators.CSS_SEL)
        return elm

    def follow_sections_sauces(self):
        self.click_element_with_wait(HomePageLocators.SPAN_SAUCES)
        WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Соусы'))
        elm = self.find_element_with_wait(HomePageLocators.CSS_SEL)
        return elm

    def follow_sections_toppings(self):
        self.click_element_with_wait(HomePageLocators.SPAN_TOPPINGS)
        WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Начинки'))
        WebDriverWait(self.driver, 10).until_not(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Булки'))        
        elm = self.find_element_with_wait(HomePageLocators.CSS_SEL)
        return elm