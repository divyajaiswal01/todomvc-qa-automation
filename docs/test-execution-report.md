# Test Execution Report – TodoMVC React

## 1. Project Information

- Application: TodoMVC React
- Application URL: https://todomvc.com/examples/react/dist/
- Testing Type: Functional Testing and Regression Testing
- Automation Framework: Playwright
- Programming Language: Python 3.11.9
- Test Runner: Pytest 9.2.0
- Browser: Chromium
- Operating System: Windows 10

## 2. Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 18 |
| Passed | 16 |
| Failed | 2 |
| Skipped | 0 |
| Pass Percentage | 88.89% |

## 3. Test Coverage

- Add single and multiple tasks
- Empty and whitespace-only task validation
- Special characters
- Edit and delete tasks
- Mark tasks completed and active
- Active, completed and all filters
- Toggle all tasks
- Clear completed tasks
- Task count validation
- Task persistence after reload
- Completed status persistence

## 4. Defects Identified

### BUG-001
Tasks disappear after refreshing the application.

### BUG-002
Completed task status does not persist after refreshing the application.

Both behaviours were reproduced manually and through automated tests.

## 5. Test Reports

- HTML Report: reports/report.html
- JUnit XML: reports/junit-results.xml

## 6. Conclusion

The TodoMVC React application passed 16 out of 18 automated regression tests.

Two persistence-related failures were identified and documented. The remaining tested functionalities passed in the Chromium execution environment.

The application was tested without modifying its source code.