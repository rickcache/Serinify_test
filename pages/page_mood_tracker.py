from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class MoodTracker:
    def __init__(self, driver):
        self.driver = driver
        self.mood_tracker_link = (By.XPATH, '/html/body/div/div/section[3]/div[1]/div/a')
        self.awesome_mood= (By.XPATH, "/html/body/div/div[1]/div/form/div[1]/label[1]")
        self.good_mood   = (By.XPATH, '/html/body/div/div[1]/div/form/div[1]/label[2]')
        self.okayish_mood = (By.XPATH, '/html/body/div/div[1]/div/form/div[1]/label[3]')
        self.bad_mood     = (By.XPATH, '/html/body/div/div[1]/div/form/div[1]/label[4]')
        self.disaster_mood = (By.XPATH, '/html/body/div/div[1]/div/form/div[1]/label[5]')
        self.day_input = (By.XPATH, '//*[@id="note"]')
        self.include_checkbox = (By.XPATH, '//*[@id="include"]')
        self.submit_mood = (By.XPATH, '/html/body/div/div[1]/div/form/button')
    
    def first_mood(self, thoughts):
        wait = WebDriverWait(self.driver, 10)
        
        mood_tracker_page = wait.until(EC.element_to_be_clickable((self.mood_tracker_link)))
        mood_tracker_page.click()
        
        awesome_mood = wait.until(EC.element_to_be_clickable((self.awesome_mood)))
        awesome_mood.click()
        
        thoughts_input = wait.until(EC.presence_of_element_located((self.day_input)))
        thoughts_input.send_keys(thoughts)
        
        include = wait.until(EC.element_to_be_clickable((self.include_checkbox)))
        include.click()
        
        submit_mood = wait.until(EC.element_to_be_clickable((self.submit_mood)))
        submit_mood.click()
        
    def second_mood(self, thoughts):
        wait = WebDriverWait(self.driver, 10)
        
        mood_tracker_page = wait.until(EC.element_to_be_clickable((self.mood_tracker_link)))
        mood_tracker_page.click()
        
        good_mood = wait.until(EC.element_to_be_clickable((self.good_mood)))
        good_mood.click()
        
        thoughts_input = wait.until(EC.presence_of_element_located((self.day_input)))
        thoughts_input.send_keys(thoughts)
        
        include = wait.until(EC.element_to_be_clickable((self.include_checkbox)))
        include.click()
        
        submit_mood = wait.until(EC.element_to_be_clickable((self.submit_mood)))
        submit_mood.click()    
    
    
    def third_mood(self, thoughts):
        wait = WebDriverWait(self.driver, 10)
        
        mood_tracker_page = wait.until(EC.element_to_be_clickable((self.mood_tracker_link)))
        mood_tracker_page.click()
        
        okayish_mood = wait.until(EC.element_to_be_clickable((self.okayish_mood)))
        okayish_mood.click()
        
        thoughts_input = wait.until(EC.presence_of_element_located((self.day_input)))
        thoughts_input.send_keys(thoughts)
        
        include = wait.until(EC.element_to_be_clickable((self.include_checkbox)))
        include.click()
        
        submit_mood = wait.until(EC.element_to_be_clickable((self.submit_mood)))
        submit_mood.click()    
        
    def fourth_mood(self, thoughts):
        wait = WebDriverWait(self.driver, 10)
        
        mood_tracker_page = wait.until(EC.element_to_be_clickable((self.mood_tracker_link)))
        mood_tracker_page.click()
        
        bad_mood = wait.until(EC.element_to_be_clickable((self.bad_mood)))
        bad_mood.click()
        
        thoughts_input = wait.until(EC.presence_of_element_located((self.day_input)))
        thoughts_input.send_keys(thoughts)
        
        include = wait.until(EC.element_to_be_clickable((self.include_checkbox)))
        include.click()
        
        submit_mood = wait.until(EC.element_to_be_clickable((self.submit_mood)))
        submit_mood.click()    
        
        
    def fifth_mood(self, thoughts):
        wait = WebDriverWait(self.driver, 10)
        
        mood_tracker_page = wait.until(EC.element_to_be_clickable((self.mood_tracker_link)))
        mood_tracker_page.click()
        
        disaster_mood = wait.until(EC.element_to_be_clickable((self.disaster_mood)))
        disaster_mood.click()
        
        thoughts_input = wait.until(EC.presence_of_element_located((self.day_input)))
        thoughts_input.send_keys(thoughts)
        
        include = wait.until(EC.element_to_be_clickable((self.include_checkbox)))
        include.click()
        
        submit_mood = wait.until(EC.element_to_be_clickable((self.submit_mood)))
        submit_mood.click()    