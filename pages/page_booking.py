from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support.select import Select
import logging

class Booking:
    def __init__(self, driver):
        self.driver = driver
        self.booking_link                 = (By.XPATH, '/html/body/div/div/section[2]/div[1]/div/a')
        self.specialization_dropdown_path = (By.XPATH, '//*[@id="specialization"]')
        self.date_selection_path          = (By.XPATH, '//*[@id="calendar"]/div/div[34]')
        self.time_selection_path          = (By.XPATH, '/html/body/div/form/div/div[2]/div[1]/label[4]')
        self.therapist_dropdown_path      = (By.XPATH, '//*[@id="therapist"]')
        self.book_appointment_path        = (By.XPATH, '/html/body/div/form/div/div[2]/button')

    def booking(self):
        wait = WebDriverWait(self.driver, 10)
        
        booking_page = wait.until(
            EC.element_to_be_clickable((self.booking_link))
        )
        booking_page.click()
        
        specialization_dropdown = Select(wait.until(
            EC.presence_of_element_located((self.specialization_dropdown_path)))
        )
        specialization_dropdown.select_by_visible_text("Stress")
        
        date_section = wait.until(
            EC.element_to_be_clickable((self.date_selection_path))
        )
        date_section.click()
        
        time_selection = wait.until(
            EC.element_to_be_clickable((self.time_selection_path))
        )
        time_selection.click()
        
        therapist_dropdown = Select(wait.until(
            EC.presence_of_element_located((self.therapist_dropdown_path))
        ))
        therapist_dropdown.select_by_visible_text("Dr. Sarah Johnson")
        
        booking_appointment_bnt = wait.until(
            EC.presence_of_element_located((self.book_appointment_path))
        )
        booking_appointment_bnt.click()
        