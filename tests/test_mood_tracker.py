import pytest
import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from file_data_loader import DataLoad
from pages.page_login import Login
from pages.page_mood_tracker import MoodTracker

@pytest.mark.order(7)
@pytest.mark.mood
@pytest.mark.parametrize(
    "email, password",
    DataLoad().json_load_login("data/data_login.json")
)
@pytest.mark.parametrize(
    "thought",
    DataLoad().json_load_thought("data/data_thought.json")
)
def test_mood(driver, email, password, thought):
    wait = WebDriverWait(driver, 10)
    login = Login(driver)
    mood = MoodTracker(driver)
    
    logging.info("=" * 60)
    logging.info("Starting Meditation Mood Test")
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

    # Test each Mood
    logging.info("Starting Mood 1 test")
    mood.first_mood(thought)
    time.sleep(1)
    logging.info("Mood 1 verified successfully")

    logging.info("Starting Mood 2 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    mood.second_mood(thought)
    time.sleep(1)
    logging.info("Mood 2 verified successfully")

    logging.info("Starting Mood 3 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    mood.third_mood(thought)
    time.sleep(1)
    logging.info("Mood 3 verified successfully")

    logging.info("Starting Mood 4 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    mood.fourth_mood(thought)
    time.sleep(1)
    logging.info("Mood 4 verified successfully")

    logging.info("Starting Mood 5 test")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("http://127.0.0.1:5000/dashboard")
    wait.until(EC.url_contains("/dashboard"))
    mood.fifth_mood(thought)
    time.sleep(1)
    logging.info("Mood 5 verified successfully")


    logging.info("=" * 60)
    logging.info("Mood Tracker Test Completed Successfully")
    logging.info("=" * 60)
