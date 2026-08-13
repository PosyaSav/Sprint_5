from pages.home_page import HomePage
from urls import Urls

class TestHomePageFollowLK:
    def test_home_page_follow_in_lk_by_button_click(self, driver):  #   переход по клику на «Личный кабинет».
        home_page = HomePage(driver)    
        home_page.click_on_link_lk()    
        assert home_page.check_url_to_be_login_url() == Urls.LOGIN_URL
