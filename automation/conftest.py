import pytest
from playwright.sync_api import Page
from automation.pages.todo_page import TodoPage

BASE_URL = "https://todomvc.com/examples/react/dist/"


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture
def todo_page(page: Page) -> TodoPage:
    app = TodoPage(page, BASE_URL)
    app.open()
    # Isolate each test from tasks left by a previous browser session.
    page.evaluate("window.localStorage.clear()")
    page.reload()
    return app
