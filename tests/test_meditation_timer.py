import pytest
import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait 
from file_data_loader import DataLoad
from pages.page_login import Login
from pages.page_meditation_timer import Meditation

@pytest.mark.order(6)
@pytest.mark.timer
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)
def test_timer(driver, email, password):
    wait = WebDriverWait(driver, 10)
    login = Login(driver)
    meditation = Meditation(driver)

    logging.info("=" * 60)
    logging.info("Starting Meditation Timer Test")
    logging.info("=" * 60)

    # Go to the homepage
    logging.info("Navigating to homepage")
    driver.get("http://127.0.0.1:5000/")

    # Go to sign-in page
    logging.info("Clicking 'Sign In' link")
    sign_in_path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/section[3]/div[1]/a")))
    sign_in_path.click()

    wait.until(EC.url_contains("/register"))

    # Go to login page
    logging.info("Navigating to Login page")
    login_path = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div/div/p/a")))
    login_path.click()

    wait.until(EC.url_contains("/login"))

    # Login
    logging.info("Logging in with provided credentials")
    login.login(email, password)

    wait.until(EC.url_contains("/dashboard"))
    logging.info("Successfully logged in and navigated to dashboard")

    # Test each timer
    logging.info("Starting Timer 1 test")
    meditation.first_timer()
    time.sleep(1)
    logging.info("Timer 1 verified successfully")

    logging.info("Starting Timer 2 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    meditation.second_timer()
    time.sleep(1)
    logging.info("Timer 2 verified successfully")

    logging.info("Starting Timer 3 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    meditation.third_timer()
    time.sleep(1)
    logging.info("Timer 3 verified successfully")

    logging.info("Starting Timer 4 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    meditation.fourth_timer()
    time.sleep(1)
    logging.info("Timer 4 verified successfully")

    logging.info("=" * 60)
    logging.info("Meditation Timer Test Completed Successfully")
    logging.info("=" * 60)
