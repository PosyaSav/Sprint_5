from selenium.webdriver.common.by import By

a=".tab_tab_type_current__2BEPc>span"

class HomePageLocators:
    LINK_LK = [By.XPATH, ".//a[@href='/account']"] # ссылка Переход в личный кабинет на главной стр.
    ACCOUNT_BUTTON = [By.XPATH, ".//button[text()='Войти в аккаунт']"] # кнопка войти в аккаунт на главной стр.

    SPAN_BUNS = [By.XPATH, ".//span[text()='Булки']"]   # переключение на секцию 'Булки'
    SPAN_SAUCES = [By.XPATH, ".//span[text()='Соусы']"]   # переключение на секцию 'Соусы'
    SPAN_TOPPINGS = [By.XPATH, ".//span[text()='Начинки']"]   # переключение на секцию 'Начинки'

    CSS_SEL = [By.CSS_SELECTOR, a]  # CSS селектор для проверки переключения между секциями
