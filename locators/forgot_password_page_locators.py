from selenium.webdriver.common.by import By

class ForgotPasswordPageLocator:
    INPUT_EAMAIL_FIELD = [By.XPATH, ".//input[@name='name']"] # поле Email
    BUTTON_RECOVER = [By.XPATH, ".//button[text()='Восстановить']"] # Кнопка "Восстановить"
    LINK_LOGIN = [By.XPATH, ".//a[text()='Войти']"] # ссылка для входа уже зарегестрированных
