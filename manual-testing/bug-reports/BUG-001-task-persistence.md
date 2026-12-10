# BUG-001: Tasks Disappear After Page Refresh

**Application:** TodoMVC React  
**Module:** Task Management / Persistence  
**Severity:** High (proposed)  
**Priority:** High (proposed)  
**Status:** Open  
**Environment:** Windows 10, Chrome, Playwright Chromium

### Description
Newly created tasks are not retained after refreshing the application.

### Preconditions
TodoMVC React application is accessible.

### Steps to Reproduce
1. Open the application.
2. Add a new task.
3. Verify that the task appears.
4. Refresh the browser.
5. Check the task list.

### Expected Result
Previously created tasks should remain visible after refreshing the application.

### Actual Result
The task disappears after refreshing the browser.

### Evidence
- Reproduced manually.
- Reproduced using Playwright automation.
- Browser localStorage returned an empty array before and after reload.

### Related Failed Test Cases
- test_tasks_persist_after_page_reload
- test_completed_status_persists_after_reload

### Notes
The completed-task persistence test is also affected. Further investigation is required to establish whether both failures share the same root cause.