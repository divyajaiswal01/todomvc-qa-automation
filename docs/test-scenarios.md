# Test Scenarios

| ID | Scenario | Expected result |
|---|---|---|
| TS-001 | Add one valid task | Task appears in the list |
| TS-002 | Add multiple tasks | All tasks appear; count is correct |
| TS-003 | Submit empty task | No task is created |
| TS-004 | Submit whitespace-only task | No task is created |
| TS-005 | Add special characters | Text is displayed safely and correctly |
| TS-006 | Edit a task | Updated text replaces old text |
| TS-007 | Delete a task | Selected task is removed |
| TS-008 | Delete one of multiple tasks | Other tasks remain unchanged |
| TS-009 | Complete a task | Completed styling/state is applied |
| TS-010 | Reactivate a completed task | Task returns to active state |
| TS-011 | Filter Active | Only active tasks are shown |
| TS-012 | Filter Completed | Only completed tasks are shown |
| TS-013 | Filter All | Active and completed tasks are shown |
| TS-014 | Toggle all | All tasks become completed |
| TS-015 | Clear completed | Completed tasks are removed; active tasks remain |
| TS-016 | Reload with tasks | Tasks remain available |
| TS-017 | Reload completed task | Completion state remains |
| TS-018 | Check remaining count | Count updates after add/complete actions |
