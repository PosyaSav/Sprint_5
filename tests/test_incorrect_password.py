from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.login_page_locators import LoginPageLocators
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage

incorrect_len_password = 5

class TestLoginPageIncorrectPassword:
    def test_login_page_incorrect_password(driver):
        home_page = HomePage(driver)
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)
        
        home_page.click_on_account_button()
        login_page.click_on_registration_button()
        register_page.register(incorrect_len_password)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((LoginPageLocators.PRG_INPUT_ERROR)))
        assert driver.find_element(*LoginPageLocators.PRG_INPUT_ERROR).text == 'Некорректный пароль'
