from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait 
import logging
import pytest

class Journal:
    def __init__(self, driver):
        self.driver = driver 
        self.journal_page_link = (By.XPATH, '/html/body/div/div/section[3]/div[2]/div[1]/div/a')
        self.day_in_path       = (By.XPATH, '/html/body/div/div/div[1]/form/textarea')
        self.submit_path       = (By.XPATH, '/html/body/div/div/div[1]/form/button')
        self.journal_card      = (By.XPATH, '/html/body/div/div/div[2]/div')
                                             
    def journal(self, day):
        wait = WebDriverWait(self.driver, 10)
        
        logging.info("Directing to the journal page...")
        journal_page = wait.until(EC.element_to_be_clickable((self.journal_page_link)))
        journal_page.click()
        
        logging.info("Filling the day input")
        day_input = wait.until(EC.presence_of_element_located((self.day_in_path)))
        day_input.clear()
        day_input.send_keys(day)
        
        logging.info("Submitting")
        submit_path = wait.until(EC.presence_of_element_located((self.submit_path)))
        submit_path.click()
        
        logging.info("Testing...")
        journal_check = wait.until(EC.presence_of_element_located(self.journal_card))
        
        expected_test = "Journal saved!"
        
        assert expected_test in self.driver.page_source
        logging.info("Test Successful")