import re

import pytest
from playwright.sync_api import expect

from conftest import BASE_URL, login


@pytest.mark.smoke
def test_smk_01_login_page_loads_with_essential_elements(page_context):
    page, _ = page_context
    page.goto(BASE_URL)
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("Password")).to_be_visible()
    expect(page.get_by_role("button", name="Login")).to_be_visible()


@pytest.mark.smoke
def test_smk_02_valid_login_redirects_to_inventory(page_context):
    page, _ = page_context
    login(page)
    expect(page).to_have_url(re.compile(r"inventory.html"))
    expect(page.get_by_text("Products")).to_be_visible()


@pytest.mark.smoke
def test_smk_03_inventory_list_loads_with_products(page_context):
    page, _ = page_context
    login(page)
    expect(page.locator(".inventory_item")).to_have_count(6)


@pytest.mark.smoke
def test_smk_04_add_to_cart_updates_badge(page_context):
    page, _ = page_context
    login(page)
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")


@pytest.mark.smoke
def test_smk_05_logout_returns_to_login(page_context):
    page, _ = page_context
    login(page)
    page.locator("#react-burger-menu-btn").click()
    expect(page.locator("#logout_sidebar_link")).to_be_visible()
    page.locator("#logout_sidebar_link").click()
    expect(page.get_by_role("button", name="Login")).to_be_visible()
