import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

class DownloadBooks:
    def __init__(self, driver, download_dir):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.download_dir = download_dir
    
    def open_books_page(self):
        self.driver.get("http://127.0.0.1:5000/library")
        
        
    def download_all_books(self):
        
        for section in range(2, 6): #looping through sectiom
            for div in range(1, 4): #looping throught books
                path = f"/html/body/section[{section}]/div/div[{div}]/a" #buttons
                try:
                    link = self.wait.until(EC.element_to_be_clickable((By.XPATH, path)))
                    link.click()
                    time.sleep(2)  # small gap between downloads
                except Exception as e:
                    print(f"could not click {path} -> {e}")
        time.sleep(10)
       
        
    def verify_downloads(self, expected_count=12):

        files = os.listdir(self.download_dir)
        print(f"Files downloaded: {files}")
        return len(files) >= expected_count    