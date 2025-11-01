## Serinify - UI Test Automation Project

This project automates the **UI testing** of the Serinify web application — a mindfulness and wellness platform featuring user login, registration, mood tracking, journaling, meditation timer, and appointment booking modules.  

The goal of this project is to demonstrate **end-to-end Selenium automation** using **Pytest**, with logging, reporting, screenshots, and a modular POM (Page Object Model) structure.

---

##  Tech Stack

- **Language:** Python  
- **Framework:** Pytest  
- **Automation Tool:** Selenium WebDriver  
- **Reporting:** Pytest-HTML (self-contained reports)  
- **Data Storage:** JSON  
- **Logging:** Python `logging` module  
- **Design Pattern:** Page Object Model (POM)  

---


## Project Overview – Serinify UI Test Automation


| Feature Tested | Description |
|----------------|-------------|
| **User Registration** | Validates user registration form inputs and success message |
| **User Login** | Verifies login using valid and invalid credentials |
| **Forgot Password** | Ensures password reset page functionality |
| **Profile Editing** | Tests updating user details from the dashboard |
| **Journal Section** | Checks if user can create and save journal entries |
| **Mood Tracker** | Tests all 5 mood selections and submission flow |
| **Meditation Timer** | Verifies start, pause, and reset functionality |
| **Appointment Booking** | Automates selecting doctor, date, and time, then confirming booking |

---
---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/rickcache/Serinify_test.git

```

### Navigate to the project folder
```bash
cd Serinify_test

```


### Create a Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux

```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run all tests
```bash
pytest -v -s
```

### Run a specific test module
```bash
pytest tests/test_login.py -v -s
```

### Run tests by marker (e.g., review):
```bash
pytest -m booking -v -s      # Run only booking tests
pytest -m login -v -s        # Run only login tests
pytest -m register -v -s     # Run only register tests

```

### Generate HTML report
```bash
pytest --html=report.html -v -s
```

### Generate self-contained HTML report with screenshots
```bash
pytest -v -s --self-contained-html
```

## Project Structure
Serinify test/
│
├── data/ # JSON test data files
├── logs/ # Test execution logs
├── pages/ # Page Object files (POM)
├── reports/ # HTML reports
├── screenshots/ # Auto screenshots on pass/fail
├── tests/ # Test scripts
│
├── conftest.py # Global fixtures and setup
├── file_data_loader.py # JSON data loader
├── logger_setup.py # Logging configuration
├── pytest.ini # Pytest config and markers
├── requirements.txt # Dependencies
└── README.md # Project summary
### Framework Highlights

Page Object Model (POM) – Keeps test logic separate from page locators

Data-Driven Testing – Loads credentials and test data dynamically from JSON files

Custom Fixtures – conftest.py handles WebDriver setup, teardown, logging, and reporting

Error Capture – Screenshots and logs are automatically attached to reports on failure

Cross-Browser Ready – ChromeOptions configured; extendable for Firefox or Edge
## Tools & Libraries

Tool / Library	Purpose
Selenium WebDriver	Browser automation
Pytest	Test framework
pytest-html	Report generation
pytest-ordering / pytest-xdist	Parallel and ordered test execution
logging	Centralized test logs
os, time	File handling and waits
ChromeDriver	Browser driver for automation## Known Bugs & Issues – Serinify Web Application

Below are the **functional and UI bugs** identified during automation and manual validation of the Serinify web platform.

---

## Functional Bugs

| # | Bug Description | Module | Impact | Status |
|---|-----------------|---------|---------|--------|
| 1 | **Flash message appears incorrectly on feature pages** | All Pages | Medium | UI issue — message visibility not limited to form pages |
| 2 | **“Include note” option in the booking page has no backend connection** | Doctor Booking | High | Data not being stored or reflected in confirmation |
| 3 | **Users can make bookings for past dates** | Doctor Booking | High | No date validation implemented |
| 4 | **Forget Password feature does not function** | Authentication | Critical | Form submits but no reset action triggered |
| 5 | **After new registration, dashboard shows “Welcome Back” message** | Registration / Dashboard | Medium | Text mismatch — confusing for first-time users |
| 6 | **Missing review/feedback system for therapists** | Doctor Booking | Low | ⏳ Feature not implemented yet |

---

## UI / UX Bugs

| # | Bug Description | Module | Impact | Status |
|---|-----------------|---------|---------|--------|
| 7 | **Journal text area exceeds container boundaries** | Journal Page | Medium | CSS overflow issue |
| 8 | **Weird footer alignment and missing therapist photos** | Home Page → “Meet Our Therapists” | Low | Broken layout and missing media files |

---

## Summary

- **Total Bugs Found:** 8  
- **Critical/High:** 3  
- **Medium:** 3  
- **Low:** 2  
- **Fixed:** _Pending developer response_  
- **Re-tested:** _Not yet retested after patch_  

---

## Recommendations

1. Implement **input validation** for date fields in the booking form.  
2. Restrict flash messages to form-related actions only.  
3. Fix missing image links in the therapists’ section.  
4. Adjust CSS for journal container using `overflow: auto;` or `max-height`.  
5. Add backend logic for **password reset** and **include note** feature.  
6. Introduce a **review and rating system** for better user engagement.  

---
---


**Report Compiled By:** Rick  
**Testing Type:** Automated + Manual UI Testing  
**Tools Used:** Selenium, Pytest, HTML Report, Logging  

---

> *“Every bug tells a story — the goal of QA is to make sure the story ends well.”*

## Notes

>This project is for educational and portfolio purposes

>Demonstrates real-world automation architecture with POM and fixtures

>You can clone, modify, and expand this framework for your own learning

>This site is made by the author for sole purpose of qa testing and is ran locally 


## Author

Rick Biswas
🎓 B.Sc Computer Science | Bhairabh Ganguly College
💼 Aspiring QA Engineer | Automation Enthusiast
🌐 GitHub: rickcache