from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert 
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait 
import logging
import time
import pytest

class Meditation:
    def __init__(self, driver):
        self.driver = driver
        self.meditation_path = (By.XPATH, '/html/body/div/div/section[2]/div[2]/div/a')
        self.first_timer_path = (By.XPATH, '/html/body/div/div/div[1]/div[1]/div[1]')
        self.second_timer_path = (By.XPATH, '/html/body/div/div/div[1]/div[1]/div[2]')
        self.third_timer_path = (By.XPATH, '/html/body/div/div/div[1]/div[1]/div[3]')
        self.fourth_timer_path = (By.XPATH, '/html/body/div/div/div[1]/div[1]/div[4]')
        self.stop_time  = (By.XPATH, '//*[@id="stopBtn"]')
        self.time       = (By.ID, 'timer')
    
    def first_timer(self):
        wait = WebDriverWait(self.driver, 10)
        
        meditation_page = wait.until(
            EC.element_to_be_clickable(self.meditation_path)
        )
        meditation_page.click()
        
        # ---------- FIRST TIMER ----------
        logging.info("Starting 5 minute timer")
        wait.until(EC.element_to_be_clickable(self.first_timer_path)).click()

        value = self.driver.find_element(*self.time).text.strip()
        assert value == "5:00", f"Expected '5:00' but got '{value}'"
        logging.info(f"Timer started correctly with value {value}")

        wait.until(EC.element_to_be_clickable(self.stop_time)).click()
        try:
            alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            logging.info(f"Alert appeared with text: {alert.text}")
            alert.accept()
        except:
            logging.warning("No alert appeared after stopping timer.")
    
    
    def second_timer(self):
        wait = WebDriverWait(self.driver, 10)
        
        meditation_page = wait.until(
            EC.element_to_be_clickable(self.meditation_path)
        )
        meditation_page.click()
        
        # ---------- SECOND TIMER ----------
        logging.info("Starting 10 minute timer")
        wait.until(EC.element_to_be_clickable(self.second_timer_path)).click()

        value = self.driver.find_element(*self.time).text.strip()
        assert value == "10:00", f"Expected '10:00' but got '{value}'"
        logging.info(f"Timer started correctly with value {value}")

        wait.until(EC.element_to_be_clickable(self.stop_time)).click()
        try:
            alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            logging.info(f"Alert appeared with text: {alert.text}")
            alert.accept()
        except:
            logging.warning("No alert appeared after stopping timer.")
    
    
    def third_timer(self):
        wait = WebDriverWait(self.driver, 10)
        
        meditation_page = wait.until(
            EC.element_to_be_clickable(self.meditation_path)
        )
        meditation_page.click()
        
        # ---------- THIRD TIMER ----------
        logging.info("Starting 15 minute timer")
        wait.until(EC.element_to_be_clickable(self.third_timer_path)).click()

        value = self.driver.find_element(*self.time).text.strip()
        assert value == "15:00", f"Expected '15:00' but got '{value}'"
        logging.info(f"Timer started correctly with value {value}")

        wait.until(EC.element_to_be_clickable(self.stop_time)).click()
        try:
            alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            logging.info(f"Alert appeared with text: {alert.text}")
            alert.accept()
        except:
            logging.warning("No alert appeared after stopping timer.")
    
    
    
    def fourth_timer(self):
        wait = WebDriverWait(self.driver, 10)
        
        meditation_page = wait.until(
            EC.element_to_be_clickable(self.meditation_path)
        )
        meditation_page.click()
        
        # ---------- FOURTH TIMER ----------
        logging.info("Starting 30 minute timer")
        wait.until(EC.element_to_be_clickable(self.fourth_timer_path)).click()

        value = self.driver.find_element(*self.time).text.strip()
        assert value == "30:00", f"Expected '30:00' but got '{value}'"
        logging.info(f"Timer started correctly with value {value}")

        wait.until(EC.element_to_be_clickable(self.stop_time)).click()
        try:
            alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            logging.info(f"Alert appeared with text: {alert.text}")
            alert.accept()
        except:
            logging.warning("No alert appeared after stopping timer.")

     