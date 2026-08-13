from selenium.webdriver.common.by import By

class RegisterPageLocators:
    INPUT_NAME_FIELD = [By.XPATH, "//input[@name='name']"] # поле имени/логина 
    INPUT_EMAIL_FIELD = [By.XPATH, "//div[label[text()='Email']]/input"] # поле Email 
    INPUT_PASSWORD_FIELD = [By.XPATH, "//input[@name='Пароль']"] # Поле пароля
    BUTTON_REGISTER = [By.XPATH, ".//button[text()='Зарегистрироваться']"] # кнопка Зарегистрироваться
    LINK_LOGIN = [By.XPATH, ".//a[text()='Войти']"] # ссылка для входа уже зарегестрированных
    PRG_INPUT_ERROR = [By.XPATH, ".//p[text()='Некорректный пароль']"] # текс при некорретном пароле
