from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.delay = 10

    def find_element_with_wait(self, locator):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def click_element_with_wait(self, locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    def check_url(self, url):
        WebDriverWait(self.driver, self.delay).until(EC.url_to_be(url))
        return self.driver.current_url

    def text_present(self, locator, text):
        WebDriverWait(self.driver, self.delay).until(EC.text_to_be_present_in_element(locator, text))

    def text_not_present(self, locator, text):
            WebDriverWait(self.driver, self.delay).until_not(EC.text_to_be_present_in_element(locator, text))
