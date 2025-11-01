import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.page_login import Login
import logging
from file_data_loader import DataLoad

@pytest.mark.order(2)
@pytest.mark.login
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)
@pytest.mark.parametrize(
    "r_fullname, r_address, r_email, r_phone, r_password",
    DataLoad().json_load_register("data/data_register.json")
)
def test_login(driver, email, password, r_fullname, r_address, r_email, r_phone, r_password):
    #helpers
    login = Login(driver)
    wait = WebDriverWait(driver, 10)
    
    logging.info("Directing to the website")
    driver.get("http://127.0.0.1:5000/")
    
    logging.info("Directing to the sign in page")
    path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/section[3]/div[1]/a")))
    path.click()
    
    wait.until(EC.url_contains("/register"))
    
    login_path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div/div/p/a")))
    login_path.click()
    
    wait.until(EC.url_contains("/login"))
    
    login.login(email, password)
    
    wait.until(EC.url_contains("/dashboard"))
    
    logging.info("Testing...")
    expected_text = f"Welcome Back, {r_fullname}"
    
    assert expected_text in driver.page_source
    logging.info("Test Successful")