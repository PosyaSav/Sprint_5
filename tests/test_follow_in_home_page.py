from pages.home_page import HomePage
from pages.login_page import LoginPage
from urls import Urls

class TestLoginPageFollowHomePage:
    def test_login_page_follow_in_construct_by_button_click(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        home_page.click_on_link_lk()
        login_page.click_on_back_home_button()
        assert login_page.check_url_to_be_home_url() == Urls.HOME_URL

    def test_login_page_follow_in_cosntruct_by_logo_click(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        home_page.click_on_link_lk()
        login_page.click_on_back_home_logo()
        assert login_page.check_url_to_be_home_url() == Urls.HOME_URL
