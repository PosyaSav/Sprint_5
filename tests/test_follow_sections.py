from pages.home_page import HomePage

class TestHomePageFollowSections:
    def test_home_page_follow_sections_buns(self, driver):
        home_page = HomePage(driver)
        assert home_page.follow_sections_buns().text == 'Булки'

    def test_home_page_follow_sections_sauces(self, driver):
        home_page = HomePage(driver)
        assert home_page.follow_sections_sauces().text == 'Соусы'

    def test_home_page_follow_sections_toppings(self, driver):
        home_page = HomePage(driver)
        assert home_page.follow_sections_toppings().text == 'Начинки'
