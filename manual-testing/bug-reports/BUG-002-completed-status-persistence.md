# BUG-002: Completed Task Status Is Not Persisted After Page Refresh

**Bug ID:** BUG-002  
**Project:** TodoMVC – React  
**Module:** Task Management / Task Completion / Persistence  
**Severity:** High (Proposed)  
**Priority:** High (Proposed)  
**Status:** Open  
**Test Environment:** Windows 10, Chrome, Playwright Chromium  
**Application URL:** https://todomvc.com/examples/react/dist/

## 1. Bug Description

The completed status of a task is not retained after refreshing the application.

When a user marks a task as completed and refreshes the browser, the task disappears instead of retaining its previous state.

## 2. Preconditions

- TodoMVC React application is accessible.
- Application is opened in Chromium.
- Task list is initially empty.

## 3. Steps to Reproduce

1. Open the TodoMVC React application.
2. Enter `Remember completed` in the new task input.
3. Press Enter.
4. Verify that the task is displayed.
5. Mark the task as completed using its checkbox.
6. Verify that the task receives the completed status.
7. Refresh the browser.
8. Check whether the task and its completion status remain.

## 4. Expected Result

The task should remain visible after refreshing the browser, and its completed status should be retained.

## 5. Actual Result

The task disappears after refreshing the browser. Its completed status is not retained.

## 6. Test Execution Details

**Automation Test Case:** `test_completed_status_persists_after_reload`

**Automation Framework:** Python + Playwright + Pytest

**Execution Result:** FAILED

**Assertion Failure:**
`Locator expected to have class 'completed'`

**Actual Observation:** The task locator could not find the task after page reload.

## 7. Reproducibility

- Manual testing: Reproduced.
- Automation testing: Reproduced.
- Browser localStorage diagnostic: Empty before and after reload.

## 8. Impact

Users may lose their task information and completion progress when refreshing the application.

## 9. Evidence

Attach:
- Screenshot before refreshing, showing the completed task.
- Screenshot after refreshing, showing the empty task list.
- Pytest failure screenshot or report, if available.

## 10. Notes

This issue may share a root cause with BUG-001 (task data not persisting after refresh). Both bugs should remain separately documented because they cover different expected behaviours.

**Reported By:** QA Automation Tester  
**Status:** Open
