# QA Testing Workflow Project

This project simulates a real QA workflow including:

- Manual Test Case Design
- Bug Reporting
- API Testing
- Database Validation
- Automation Testing

The structure reflects how QA teams organize testing tasks in tools such as Jira, TestRail, and Zephyr.

## Tools Used

- Selenium
- Postman
- Python
- SQL

## Project Structure

test_cases → manual testing documentation  
bug_reports → defect tracking examples  
api_tests → API validation scripts  
db_validation → SQL database validation  
automation_tests → Selenium automation tests

## Manual Testing

Manual test cases were designed and documented for the login module.

Files:
- test_cases/login_test_cases.xlsx
- test_cases/test_case_document.md


## How to Run

1. Install dependencies
pip install selenium requests pytest

2. Run API tests
python api_tests/test_users_api.py

3. Run automation test
python automation_tests/login_test_selenium.py