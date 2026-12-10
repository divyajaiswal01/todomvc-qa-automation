
from playwright.sync_api import expect
import pytest


@pytest.mark.persistence
def test_tasks_persist_after_page_reload(todo_page):
    todo_page.add_task("Persist this task")

    todo_page.page.reload()

    expect(todo_page.task("Persist this task")).to_be_visible()


@pytest.mark.persistence
def test_count_updates_after_adding_and_completing(todo_page):
    todo_page.add_task("One")
    todo_page.add_task("Two")

    expect(todo_page.todo_count).to_contain_text("2 items left")

    todo_page.complete_task("One")

    expect(todo_page.todo_count).to_contain_text("1 item left")


@pytest.mark.persistence
def test_completed_status_persists_after_reload(todo_page):
    todo_page.add_task("Remember completed")
    todo_page.complete_task("Remember completed")

    todo_page.page.reload()

    expect(todo_page.task("Remember completed")).to_have_class("completed")
