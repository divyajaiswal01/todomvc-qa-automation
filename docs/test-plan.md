# Test Plan – TodoMVC React

## Objective
Validate the core functionality, usability and persistence behaviour of the TodoMVC React example at https://todomvc.com/examples/react/dist/.

## Scope
- Add tasks, including empty/whitespace validation
- Edit and delete tasks
- Complete and reactivate tasks
- Toggle all tasks
- All, Active and Completed filters
- Clear completed tasks
- Remaining-item count
- Persistence after reload

## Out of scope
- Backend/API testing (the reference is a client-side demo)
- Authentication, roles and multi-user access
- Performance, security and accessibility certification
- Browser/device combinations not configured in the test run

## Test approach
Perform exploratory/manual checks first, then automate stable functional scenarios using Python, Playwright, Pytest and the Page Object Model. Run tests in Chromium by default; expand to Firefox and WebKit where installed.

## Entry criteria
Application is reachable; Python environment and browser binaries are installed; dependencies are installed.

## Exit criteria
All planned tests have an execution result; failures are investigated; known defects and environment limitations are documented; regression suite is green or exceptions are recorded.

## Risks
The demo is a third-party hosted site and may change or become unavailable. Selectors may need maintenance if its UI changes. Tests require internet access.
