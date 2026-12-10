from playwright.sync_api import expect


def test_mark_task_completed(todo_page):
    todo_page.add_task("Completed task")
    todo_page.complete_task("Completed task")
    expect(todo_page.task("Completed task")).to_have_class("completed")
    expect(todo_page.todo_count).to_contain_text("0 items left")


def test_mark_completed_task_active_again(todo_page):
    todo_page.add_task("Toggle me")
    todo_page.complete_task("Toggle me")
    todo_page.activate_task("Toggle me")
    expect(todo_page.task("Toggle me")).not_to_have_class("completed")
    expect(todo_page.todo_count).to_contain_text("1 item left")


def test_active_filter(todo_page):
    todo_page.add_task("Active task")
    todo_page.add_task("Done task")
    todo_page.complete_task("Done task")
    todo_page.filter_by("Active")
    expect(todo_page.task("Active task")).to_be_visible()
    expect(todo_page.task("Done task")).to_be_hidden()


def test_completed_filter(todo_page):
    todo_page.add_task("Active task")
    todo_page.add_task("Done task")
    todo_page.complete_task("Done task")
    todo_page.filter_by("Completed")
    expect(todo_page.task("Done task")).to_be_visible()
    expect(todo_page.task("Active task")).to_be_hidden()


def test_all_filter_shows_every_task(todo_page):
    todo_page.add_task("Active task")
    todo_page.add_task("Done task")
    todo_page.complete_task("Done task")
    todo_page.filter_by("Completed")
    todo_page.filter_by("All")
    expect(todo_page.todo_items).to_have_count(2)


def test_toggle_all_tasks(todo_page):
    todo_page.add_task("First")
    todo_page.add_task("Second")
    todo_page.toggle_all.check()
    expect(todo_page.task("First")).to_have_class("completed")
    expect(todo_page.task("Second")).to_have_class("completed")


def test_clear_completed_tasks(todo_page):
    todo_page.add_task("Keep active")
    todo_page.add_task("Remove completed")
    todo_page.complete_task("Remove completed")
    todo_page.clear_completed_tasks()
    expect(todo_page.todo_items).to_have_count(1)
    expect(todo_page.task("Keep active")).to_be_visible()
