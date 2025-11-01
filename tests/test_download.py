import pytest
import os
import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.page_downloads import DownloadBooks
from file_data_loader import DataLoad

@pytest.mark.xfail(reason="Some books are missing from the website (only 10 available instead of 12)")
@pytest.mark.order(10)
@pytest.mark.download
def test_download():
    download_dir = os.path.abspath("downloads")
    
    if not os.path.exists(download_dir):
       os.makedirs(download_dir)
       
    chrome_options = Options()
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }   
    chrome_options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        logging.info("Opening Books Page")
        books = DownloadBooks(driver, download_dir)
        driver.get("http://127.0.0.1:5000/")
        books.open_books_page()
        
        
        logging.info("Downloading all available books")
        books.download_all_books()

        logging.info("Verifying downloaded files")
        assert books.verify_downloads(12), "Not all books were downloaded successfully"

        logging.info("✅ All books downloaded successfully!")

    finally:
        driver.quit()