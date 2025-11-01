from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait 
import logging

class ForgetPassword:
    def __init__(self, driver):
        self.driver = driver
        self.path1_link = (By.XPATH, '/html/body/section[3]/div[1]/a')
        self.path2_link = (By.XPATH, '/html/body/div/div/p/a')
        self.forget_password_link = (By.XPATH, '/html/body/div/div/a')
        
        
    def forget_password(self):
        wait = WebDriverWait(self.driver, 10)
        
        logging.info("Directing to the registration page")
        regi_page = wait.until(EC.element_to_be_clickable(self.path1_link))
        regi_page.click()
        
        logging.info("Directing to the login page")
        
        login_page = wait.until(EC.element_to_be_clickable(self.path2_link))
        login_page.click()
        
        logging.info("Clicking forget password link")
        forget_password = wait.until(EC.element_to_be_clickable(self.forget_password_link))  
        forget_password.click()
        
        logging.info("Link Clicked")  