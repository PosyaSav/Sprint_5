from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.home_page_locators import HomePageLocators
from pages.home_page import HomePage

class TestHomePageFollowSections:
    def test_home_page_follow_sections_buns(driver):
        home_page = HomePage(driver)
        home_page.click_element_with_wait(HomePageLocators.SPAN_TOPPINGS)
        home_page.click_element_with_wait(HomePageLocators.SPAN_BUNS)
        WebDriverWait(driver, 10).until_not(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Начинки'))
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Булки'))

        assert driver.find_element(*HomePageLocators.CSS_SEL).text == 'Булки'

    def test_home_page_follow_sections_sauces(driver):
        home_page = HomePage(driver)
        home_page.click_element_with_wait(HomePageLocators.SPAN_SAUCES)
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Соусы'))
        assert driver.find_element(*HomePageLocators.CSS_SEL).text == 'Соусы'

    def test_home_page_follow_sections_toppings(driver):
        home_page = HomePage(driver)
        home_page.click_element_with_wait(HomePageLocators.SPAN_TOPPINGS)
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(HomePageLocators.CSS_SEL, 'Начинки'))
        assert driver.find_element(*HomePageLocators.CSS_SEL).text == 'Начинки'
