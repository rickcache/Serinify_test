from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from file_data_loader import DataLoad
import logging 

class Register:
    def __init__(self, driver):
        self.driver = driver
        self.full_name_in = (By.XPATH, '/html/body/div/form/input[1]')
        self.address_in   = (By.XPATH, '/html/body/div/form/input[2]')
        self.email_in     = (By.XPATH, '/html/body/div/form/input[3]')
        self.phone_in     = (By.XPATH, '/html/body/div/form/input[4]')
        self.password_in  = (By.XPATH, '/html/body/div/form/input[5]')
        self.register_btn  = (By.XPATH, '/html/body/div/form/button')
    
    def register(self, r_fullname, r_address, r_email, r_phone, r_password):
        wait = WebDriverWait(self.driver, 10)
        
        fullname = wait.until(EC.presence_of_element_located((self.full_name_in)))
        fullname.send_keys(r_fullname)
        
        address = wait.until(EC.presence_of_element_located((self.address_in)))
        address.send_keys(r_address)
        
        email = wait.until(EC.presence_of_element_located((self.email_in)))
        email.send_keys(r_email)
        
        phone = wait.until(EC.presence_of_element_located((self.phone_in)))
        phone.send_keys(r_phone)
        
        password = wait.until(EC.presence_of_element_located((self.password_in)))
        password.send_keys(r_password) 
        
        register_button = wait.until(EC.element_to_be_clickable((self.register_btn)))
        register_button.click()   