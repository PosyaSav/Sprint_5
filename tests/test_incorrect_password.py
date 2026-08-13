from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage

incorrect_len_password = 5

class TestLoginPageIncorrectPassword:
    def test_login_page_incorrect_password(self, driver):
        home_page = HomePage(driver)
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)
        
        home_page.click_on_account_button()
        login_page.click_on_registration_button()
        register_page.register(incorrect_len_password)
        assert register_page.wait_input_error().text == 'Некорректный пароль'

