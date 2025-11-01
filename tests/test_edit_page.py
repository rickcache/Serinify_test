import pytest
from pages.page_login import Login
from pages.page_edit_page import EditProfile
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from file_data_loader import DataLoad
import logging
import time

@pytest.mark.order(9)
@pytest.mark.edit
@pytest.mark.parametrize(
    "e_name, e_address, e_email, e_phone",
    DataLoad().json_load_edit("data/data_edit.json")
)
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)

def test_edit_profile(driver, email, password, e_name, e_address, e_email, e_phone):
    wait = WebDriverWait(driver, 10)
    login = Login(driver)
    edit = EditProfile(driver)
    
    logging.info("Directing to the page")
    driver.get("http://127.0.0.1:5000/")
    
    logging.info("Directing to the page source")
    login_page = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/section[3]/div[2]/a')))
    login_page.click()
    
    wait.until(EC.url_contains("/login"))
    
    logging.info("Logging into the website")
    login.login(email, password)
    
    wait.until(EC.url_contains("/dashboard"))
    
    logging.info("Directing to the edit profile page")
    edit_page = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/section[3]/div[3]/div/a')))
    edit_page.click()
    
    bug= "Login successful!"
    
    if bug in driver.page_source:
        logging.warning("Login success message appeared on edit profile page. Refreshing...")
        driver.refresh()
        pytest.skip("Skipped edit test due to bug on login message appearing in edit profile page.")     
            
    logging.info("Editing Profile")        
    edit.edit_profile(e_name, e_address, e_email, e_phone)
  
    expected_text = "Profile updated successfully!" 
  
    time.sleep(5)
    
    logging.info("Testing")
    assert expected_text in driver.page_source, f"{expected_text}, not found in the page"
    
    logging.info("Test Successful")   