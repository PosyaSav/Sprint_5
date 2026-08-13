from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.home_page import HomePage
from urls import Urls

class TestHomePageFollowLK:
    def test_home_page_follow_in_lk_by_button_click(self, driver):  #   переход по клику на «Личный кабинет».
        home_page = HomePage(driver)    
        home_page.click_on_link_lk()    
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.LOGIN_URL))
        assert driver.current_url == Urls.LOGIN_URL
