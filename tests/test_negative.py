import pytest
from playwright.sync_api import expect

from conftest import BASE_URL, login


@pytest.mark.negative
def test_neg_01_locked_out_user_cannot_login(page_context):
    page, _ = page_context
    login(page, username="locked_out_user", password="secret_sauce")
    expect(page.locator('[data-test="error"]')).to_contain_text("locked out")


@pytest.mark.negative
def test_neg_02_invalid_password_shows_error(page_context):
    page, _ = page_context
    login(page, username="standard_user", password="wrong_password")
    expect(page.locator('[data-test="error"]')).to_contain_text("Username and password do not match")


@pytest.mark.negative
def test_neg_03_checkout_blocks_empty_first_name(page_context):
    page, _ = page_context
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()

    page.locator('[data-test="lastName"]').fill("Ali")
    page.locator('[data-test="postalCode"]').fill("12345")
    page.locator('[data-test="continue"]').click()

    expect(page.locator('[data-test="error"]')).to_contain_text("First Name is required")
