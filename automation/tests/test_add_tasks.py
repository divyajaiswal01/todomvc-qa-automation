import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_add_single_task(todo_page):
    todo_page.add_task("Buy groceries")
    expect(todo_page.task("Buy groceries")).to_be_visible()
    expect(todo_page.todo_count).to_contain_text("1 item left")


def test_add_multiple_tasks(todo_page):
    for task in ["Read a book", "Practice Python", "Go for a walk"]:
        todo_page.add_task(task)
    expect(todo_page.todo_items).to_have_count(3)
    expect(todo_page.todo_count).to_contain_text("3 items left")


def test_whitespace_only_task_is_not_added(todo_page):
    todo_page.new_todo.fill("   ")
    todo_page.new_todo.press("Enter")
    expect(todo_page.todo_items).to_have_count(0)


def test_empty_task_is_not_added(todo_page):
    todo_page.new_todo.press("Enter")
    expect(todo_page.todo_items).to_have_count(0)


def test_task_with_special_characters(todo_page):
    task = "Pay bill & submit report!"
    todo_page.add_task(task)
    expect(todo_page.task(task)).to_be_visible()
