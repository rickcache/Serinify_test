import pytest
from pages.page_register import Register
from pages.page_login import Login
from file_data_loader import DataLoad
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

@pytest.mark.order(1)
@pytest.mark.register
@pytest.mark.parametrize(
    "r_fullname, r_address, r_email, r_phone, r_password",
    DataLoad().json_load_register("data/data_register.json")
)
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)

def test_register(driver, r_fullname, r_address, r_email, r_phone, r_password, email, password):
    #Helpers
    register = Register(driver)
    login = Login(driver)
    wait = WebDriverWait(driver, 10)
    
    logging.info("Directing to the website")
    driver.get("http://127.0.0.1:5000")
    
    logging.info("Directing to the sign up page")
    path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/section[3]/div[1]/a")))
    path.click()
    
    wait.until(EC.url_contains("/register"))
    
    logging.info("Registering...")
    register.register(r_fullname, r_address, r_email, r_phone, r_password)
    
    wait.until(EC.url_contains("/login"))
    
    logging.info("Logging in with the credentials...")
    login.login(email, password)
    
    wait.until(EC.url_contains("/dashboard"))
    
    logging.info("Testing...")
    expected_text = f"Welcome Back, {r_fullname}"
    
    assert expected_text in driver.page_source
    logging.info("Test Successful")