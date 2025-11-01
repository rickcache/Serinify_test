import pytest
from pages.page_login import Login
from pages.page_journal import Journal
from file_data_loader import DataLoad
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

@pytest.mark.order(8)
@pytest.mark.journal
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)
@pytest.mark.parametrize(
    "day",
    DataLoad().json_load_journal("data/data_journal.json")
)
def test_journal(driver, email, password, day):
    wait = WebDriverWait(driver, 10)
    login = Login(driver)
    journal = Journal(driver)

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
    
    logging.info("Starting the test")
    journal.journal(day)
    
    logging.info("Ending Test")