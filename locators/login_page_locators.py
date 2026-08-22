from selenium.webdriver.common.by import By

class LoginPageLocators:
    INPUT_NAME_FIELD = [By.XPATH, ".//input[@name='name']"] # поле логина
    INPUT_PASSWORD_FIELD = [By.XPATH, ".//input[@name='Пароль']"] # Поле пароля
    BUTTON_LOGIN = [By.XPATH, ".//button[text()='Войти']"] # Кнопка "Войти"
    LINK_REGISTRATION = [By.XPATH, ".//a[@href='/register']"] # ссылка для перехода на стр регистрации
    LINK_FORGOT_PASSWORD = [By.XPATH, ".//a[@href='/forgot-password']"] # ссылка для перехода на стр восстан. пароля    
    LINK_BACK_HOME = [By.XPATH, ".//li/a[@href='/']"]  # ссылка Переход из личного кабинета в конструктор
    LOGO_LINK_BACK_HOME = [By.XPATH, ".//div/a[@href='/']"]  # ссылка Переход из личного кабинета в конструктор
    #PRG_INPUT_ERROR = [By.XPATH, ".//p[text()='Некорректный пароль']"] # текс при некорретном пароле
