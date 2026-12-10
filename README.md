# TodoMVC React – End-to-End QA Automation Framework

A Python-based end-to-end test automation project developed to validate the functionality of the TodoMVC React web application using Playwright and Pytest.

The project follows the Page Object Model (POM) design pattern and includes functional testing, negative testing, regression testing, defect documentation, and automated test reporting.

**Application Under Test:** https://todomvc.com/examples/react/dist/

## Project Overview

The objective of this project is to evaluate the functionality, usability, and reliability of the TodoMVC React application through manual testing and automated browser testing.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution framework |
| Page Object Model | Automation framework design |
| pytest-html | HTML test reporting |
| JUnit XML | Structured test reporting |
| Git & GitHub | Version control |
| GitHub Actions | CI/CD automation |

## Features Tested

### Task Management
- Add a single task.
- Add multiple tasks.
- Validate empty task submission.
- Validate whitespace-only task submission.
- Add tasks containing special characters.
- Edit existing tasks.
- Delete individual tasks.

### Task Completion
- Mark tasks as completed.
- Mark completed tasks as active again.
- Complete all tasks.
- Clear completed tasks.

### Filtering
- Display all tasks.
- Display active tasks.
- Display completed tasks.

### Task Count and Persistence
- Verify task count after adding tasks.
- Verify task count after completing tasks.
- Verify task persistence after browser reload.
- Verify completed task status after browser reload.

## Project Structure

```text
todomvc-qa/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── automation/
│   ├── pages/
│   │   └── todo_page.py
│   │
│   ├── tests/
│   │   ├── test_add_tasks.py
│   │   ├── test_edit_delete.py
│   │   ├── test_completion_filters.py
│   │   └── test_persistence_count.py
│   │
│   └── conftest.py
│
├── docs/
│   ├── test-plan.md
│   ├── test-scenarios.md
│   ├── test-execution-report.md
│   └── bug-report-summery.md
│
├── manual-testing/
│   ├── test-cases.xlm
│   └── bug-reports/
│       ├── BUG-001-task-persistence.md
│       └── BUG-002-completed-status-persistence.md
│
├── reports/
│   ├── report.html
│   └── junit-results.xml
│
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites
- Python 3.11 or above
- VS Code
- Git
- Internet connection

### Windows Setup (PowerShell)

**1. Clone the repository**

```powershell
https://github.com/divyajaiswal01/todomvc-qa-automation
 https://todomvc.com/examples/react/dist/

```

**2. Create a virtual environment**

```powershell
py -3.11 -m venv .venv
```

**3. Activate the virtual environment**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**4. Install dependencies**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**5. Install Playwright Chromium**

```powershell
python -m playwright install chromium
```

## Test Execution

### Run all automated tests

```powershell
pytest --browser chromium -v
```

### Run individual test modules

```powershell
pytest automation/tests/test_add_tasks.py -v

pytest automation/tests/test_edit_delete.py -v

pytest automation/tests/test_completion_filters.py -v

pytest automation/tests/test_persistence_count.py -v
```

### Run tests on other browsers

Install browser binaries:

```powershell
python -m playwright install firefox webkit
```

Run:

```powershell
pytest --browser firefox -v
pytest --browser webkit -v
```

## Test Reports

Generate HTML and JUnit XML reports:

```powershell
pytest --browser chromium -v --html=reports/report.html --self-contained-html --junitxml=reports/junit-results.xml
```

**HTML Report:** `reports/report.html`

**JUnit XML Report:** `reports/junit-results.xml`

The HTML report provides a readable test execution summary, while JUnit XML can be integrated with CI/CD systems.

## Test Execution Results

**Latest recorded execution:** Chromium

| Metric | Result |
|---|---:|
| Total Test Cases | 18 |
| Passed | 16 |
| Failed | 2 |
| Skipped | 0 |
| Pass Percentage | 88.89% |

## Test Execution Evidence

### 1. Automated Test Execution

The test suite was executed using Pytest and Playwright.

![Test Execution](screenshots/test-execution.png)

### 2. HTML Test Report

An HTML report was generated using `pytest-html` to review test execution results.

![HTML Test Report](screenshots/html-reports.png)

### 3. GitHub Actions – CI Execution

The automation suite was also executed through GitHub Actions.

![GitHub Actions](screenshots/github-actions.png)


### Defects Identified

**BUG-001: Tasks disappear after page refresh**

- Expected: Tasks should remain available after refreshing the application.
- Actual: All tasks disappear after refreshing.
- Reproduced manually and through Playwright.

**BUG-002: Completed task status does not persist after page refresh**

- Expected: Previously completed tasks should retain their completed status.
- Actual: The completed task is unavailable after refreshing.
- Reproduced through Playwright.

Both defects are documented separately in the bug reports.

### Test Execution Conclusion

The application passed 16 out of 18 automated test cases.

Two persistence-related test cases failed during execution. These behaviours were also reproduced manually.

The findings are documented as application defects rather than masking the failures in automation.

## Test Isolation

The test fixture initializes the application with a clean task list before each test to prevent test data from affecting subsequent executions.

The persistence test cases intentionally reload the application without resetting browser storage between the task creation and reload steps.

The observed behaviour of the hosted application is that tasks disappear after refreshing.

## Important Notes

- This project tests the publicly hosted TodoMVC React application.
- The original application source code has not been modified.
- The project requires internet access.
- Application changes or third-party outages may affect test results.
- Selectors are maintained in the Page Object Model.
- The recorded results apply to the stated Chromium execution environment.

## Skills Demonstrated

- Manual Software Testing
- Functional Testing
- Negative Testing
- Regression Testing
- Test Case Design
- Bug Reporting
- Python Programming
- Playwright Automation
- Pytest Framework
- Page Object Model
- HTML and XML Test Reporting
- GitHub Actions CI/CD

## Author

**Divya Jaiswal**

GitHub: https://github.com/divyajaiswal01

LinkedIn: https://www.linkedin.com/in/divya-jaiswal-82495a2a1/