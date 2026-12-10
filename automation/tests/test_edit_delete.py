from playwright.sync_api import expect


def test_edit_task(todo_page):
    todo_page.add_task("Old task")
    todo_page.edit_task("Old task", "Updated task")
    expect(todo_page.task("Updated task")).to_be_visible()
    expect(todo_page.task("Old task")).to_have_count(0)


def test_delete_task(todo_page):
    todo_page.add_task("Task to delete")
    todo_page.delete_task("Task to delete")
    expect(todo_page.todo_items).to_have_count(0)


def test_delete_one_task_keeps_other_tasks(todo_page):
    todo_page.add_task("Keep this")
    todo_page.add_task("Delete this")
    todo_page.delete_task("Delete this")
    expect(todo_page.task("Keep this")).to_be_visible()
    expect(todo_page.todo_items).to_have_count(1)
