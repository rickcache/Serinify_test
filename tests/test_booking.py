import pytest
from pages.page_login import Login
from pages.page_booking import Booking
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from file_data_loader import DataLoad
import logging
import time

@pytest.mark.order(4)
@pytest.mark.booking
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)
def test_booking(driver, email, password):
    wait = WebDriverWait(driver, 10)
    login = Login(driver)
    book = Booking(driver)
    
    logging.info("Directing to the website")
    driver.get("http://127.0.0.1:5000/")
    
    logging.info("Directing to the registration page")
    path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/section[3]/div[1]/a")))
    path.click()
    
    wait.until(EC.url_contains("/register"))
    
    logging.info("Directing to the login page")
    login_path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div/div/p/a")))
    login_path.click()    
    
    wait.until(EC.url_contains("/login"))
    
    logging.info("Logging into the website")
    login.login(email, password)
    
    wait.until(EC.url_contains("/dashboard"))
    
    logging.info("Booking Appointment...")
    book.booking()
    
    logging.info("Testing")
    time.sleep(3)
    
    expected_text = "Appointment booked successfully!"
    
    assert expected_text in driver.page_source
    logging.info('Test Successful')