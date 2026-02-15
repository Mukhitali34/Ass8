import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.saucedemo.com/"

BROWSER_MATRIX = [
    ("chromium", None),
    ("firefox", None),
    ("chromium", "Pixel 5"),
]


@pytest.fixture(params=BROWSER_MATRIX, ids=["chromium", "firefox", "mobile-chrome"])
def page_context(request):
    browser_name, device_name = request.param
    with sync_playwright() as p:
        browser_type = getattr(p, browser_name)
        browser = browser_type.launch(headless=True)

        context_kwargs = {}
        if device_name:
            context_kwargs.update(p.devices[device_name])

        context = browser.new_context(**context_kwargs)
        page = context.new_page()

        yield page, request.param

        context.close()
        browser.close()


def login(page, username="standard_user", password="secret_sauce"):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
