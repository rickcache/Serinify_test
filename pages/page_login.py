from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class Login:
    def __init__(self, driver):
        self.driver = driver
        self.email_in = (By.XPATH, '/html/body/div/form/input[1]')
        self.password_in = (By.XPATH, '/html/body/div/form/input[2]')
        self.login_btn = (By.XPATH, '/html/body/div/form/button')
        
    def login(self, email, password):
        wait = WebDriverWait(self.driver, 10)
        
        email_input = wait.until(EC.presence_of_element_located((self.email_in)))
        email_input.send_keys(email)
        
        password_input = wait.until(EC.presence_of_element_located((self.password_in)))
        password_input.send_keys(password)
        
        login_button = wait.until(EC.element_to_be_clickable((self.login_btn)))
        login_button.click()
        
        