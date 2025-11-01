import pytest
from pages.page_login import Login
from pages.page_booking import Booking
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from file_data_loader import DataLoad
import logging
import time

@pytest.mark.order(5)
@pytest.mark.booking_check
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)
def test_booking_check(driver, email, password):
    wait = WebDriverWait(driver, 10)
    login = Login(driver)
    book = Booking(driver)
    
    driver.get("http://127.0.0.1:5000/")
    
    path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/section[3]/div[1]/a")))
    path.click()
    
    wait.until(EC.url_contains("/register"))
    
    login_path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div/div/p/a")))
    login_path.click()    
    
    wait.until(EC.url_contains("/login"))
    
    login.login(email, password)
    
    wait.until(EC.url_contains("/dashboard"))
    
    book.booking()
    
    time.sleep(3)
    
    expected_text = "Appointment booked successfully!"
    assert expected_text in driver.page_source
    
    #refreshes and goes back
    driver.back()
    #goes back to dashboard
    driver.back()
    
    wait.until(EC.url_contains("/dashboard"))
    
    element = wait.until(
        EC.presence_of_element_located((By.XPATH, '/html/body/div/div/section[1]/div/div'))
    )
    
    assert element.is_displayed(), "Dashboard element not visible after going back."
    