from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time
class EditProfile:
    def __init__(self, driver):
        self.driver = driver
        self.page   = (By.XPATH, '/html/body/div/div/section[3]/div[3]/div/a')
        self.name_in = (By.XPATH, '//*[@id="name"]')
        self.address_in = (By.XPATH, '//*[@id="address"]')
        self.email_in   = (By.XPATH, '//*[@id="email"]')
        self.phone_in   = (By.XPATH, '//*[@id="phone"]')
        self.button_path = (By.XPATH, "//form//button[@type='submit']")

        
        
    def edit_profile(self, name, address, email, phone):
        wait = WebDriverWait(self.driver, 10)
        
        wait.until(EC.url_contains("/edit-profile"))        
        
        logging.info("Editing name")
        name_input = wait.until(EC.presence_of_element_located((self.name_in)))
        name_input.clear()
        name_input.send_keys(name)
        
        logging.info("Editing the address")
        address_input = wait.until(EC.presence_of_element_located((self.address_in)))
        address_input.clear()
        address_input.send_keys(address)
        
        logging.info("Editing email")
        email_input = wait.until(EC.presence_of_element_located((self.email_in)))
        email_input.clear()
        email_input.send_keys(email)
        
        logging.info("Editing phone")
        phone_input = wait.until(EC.presence_of_element_located((self.phone_in)))
        phone_input.clear()
        phone_input.send_keys(phone)
        
        logging.info("Clicking button")
        wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div/section[3]/div[3]/div/a')))
        time.sleep(1)
        edit_page = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/section[3]/div[3]/div/a')))
        edit_page.click()
        logging.info("Button clicked")
        
        