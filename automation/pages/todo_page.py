from playwright.sync_api import Page, Locator, expect


class TodoPage:
    """Page Object for the TodoMVC React example."""

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url
        self.new_todo = page.locator(".new-todo")
        self.todo_items = page.locator(".todo-list li")
        self.todo_labels = page.locator(".todo-list li label")
        self.footer = page.locator(".footer")
        self.todo_count = page.locator(".todo-count")
        self.filters = page.locator(".filters")
        self.clear_completed = page.get_by_role("button", name="Clear completed")
        self.toggle_all = page.locator(".toggle-all")

    def open(self):
        self.page.goto(self.base_url)
        expect(self.new_todo).to_be_visible()

    def add_task(self, task: str):
        self.new_todo.fill(task)
        self.new_todo.press("Enter")

    def task(self, task: str) -> Locator:
        return self.todo_items.filter(has=self.page.get_by_text(task, exact=True))

    def complete_task(self, task: str):
        self.task(task).locator(".toggle").check()

    def activate_task(self, task: str):
        self.task(task).locator(".toggle").uncheck()

    def edit_task(self, old_text: str, new_text: str):
        item = self.task(old_text)
        item.locator("label").dblclick()
        editor = item.locator("input.edit")
        editor.fill(new_text)
        editor.press("Enter")

    def delete_task(self, task: str):
        item = self.task(task)
        item.hover()
        item.locator("button.destroy").click()

    def filter_by(self, name: str):
        self.filters.get_by_role("link", name=name, exact=True).click()

    def clear_completed_tasks(self):
        self.clear_completed.click()

    def task_count_text(self) -> str:
        return self.todo_count.inner_text()
