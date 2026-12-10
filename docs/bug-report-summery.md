# Bug Report Summary

## Project
**TodoMVC React – End-to-End QA Automation**

**Application Under Test:** https://todomvc.com/examples/react/dist/

## Summary of Defects

| Bug ID | Bug Title | Severity | Status |
|---|---|---|---|
| BUG-001 | Tasks disappear after page refresh | High | Open |
| BUG-002 | Completed task is not retained after page refresh | High | Open |

## BUG-001: Tasks Disappear After Page Refresh

- **Module:** Task Management
- **Severity:** High (proposed)
- **Priority:** High (proposed)
- **Precondition:** TodoMVC application is open.
- **Steps to Reproduce:**
  1. Open the TodoMVC application.
  2. Add a new task.
  3. Verify that the task appears in the list.
  4. Refresh the browser.
- **Expected Result:** The task should remain visible after refreshing the page.
- **Actual Result:** The task disappears after refreshing the page.
- **Reproducibility:** Reproduced manually and through automation.
- **Automation Test:** `test_tasks_persist_after_page_reload`

## BUG-002: Completed Task Is Not Retained After Page Refresh

- **Module:** Task Completion / Persistence
- **Severity:** High (proposed)
- **Priority:** High (proposed)
- **Precondition:** TodoMVC application is open.
- **Steps to Reproduce:**
  1. Open the TodoMVC application.
  2. Add a new task.
  3. Mark the task as completed.
  4. Refresh the browser.
- **Expected Result:** The task should remain available with its completed status.
- **Actual Result:** The task disappears after refreshing the page, so its completed status cannot be verified.
- **Reproducibility:** Detected through automation; general task disappearance was also reproduced manually.
- **Automation Test:** `test_completed_status_persists_after_reload`

## Test Execution Summary

| Metric | Result |
|---|---:|
| Total automated tests | 18 |
| Passed | 16 |
| Failed | 2 |
| Pass percentage | 88.89% |

## Notes

- Both failures relate to task persistence after a browser refresh.
- The root cause has not been confirmed because the hosted application source code is not available.
- Severity and priority are proposed assessments and may be revised based on business