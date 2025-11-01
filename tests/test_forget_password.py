import pytest
from pages.page_login import Login
from pages.page_forget_password import ForgetPassword
from file_data_loader import DataLoad
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

@pytest.mark.order(3)
@pytest.mark.forget_password
@pytest.mark.xfail(reason="Known app bug: Forgot Password link not functional (BUG-007)")
def test_forget_password(driver):
    wait = WebDriverWait(driver, 10)
    forget = ForgetPassword(driver)
    
    logging.info("Directing to the website")
    driver.get("http://127.0.0.1:5000/")
    
    logging.info("Directing to the forget password website")
    forget.forget_password()
    
    logging.info("Testing")
    expected_url = "http://127.0.0.1:5000/forget_password"
    actual_url = driver.current_url
    
    assert driver.current_url == expected_url,  f"Test failed - expected {expected_url}, got {actual_url}"
    logging.info("Test Successful")
    