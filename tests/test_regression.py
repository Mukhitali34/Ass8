import re

import pytest
from playwright.sync_api import expect

from conftest import login


@pytest.mark.regression
def test_reg_01_sort_low_to_high(page_context):
    page, _ = page_context
    login(page)
    page.locator('[data-test="product-sort-container"]').select_option("lohi")
    expect(page.locator(".inventory_item_price").first).to_have_text("$7.99")


@pytest.mark.regression
def test_reg_02_product_details_and_back_navigation(page_context):
    page, _ = page_context
    login(page)
    page.locator('[data-test="item-4-title-link"]').click()
    expect(page).to_have_url(re.compile(r"inventory-item.html"))
    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text("Sauce Labs Backpack")
    page.get_by_role("button", name="Back to products").click()
    expect(page).to_have_url(re.compile(r"inventory.html"))


@pytest.mark.regression
def test_reg_03_cart_keeps_selected_item(page_context):
    page, _ = page_context
    login(page)
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page.locator(".cart_item")).to_have_count(1)
    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text("Sauce Labs Bike Light")


@pytest.mark.regression
def test_reg_04_complete_checkout_valid_data(page_context):
    page, _ = page_context
    login(page)
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()

    page.locator('[data-test="firstName"]').fill("Mukh")
    page.locator('[data-test="lastName"]').fill("Ali")
    page.locator('[data-test="postalCode"]').fill("12345")
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url(re.compile(r"checkout-step-two.html"))
    page.locator('[data-test="finish"]').click()
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")


@pytest.mark.regression
def test_reg_05_remove_item_from_cart(page_context):
    page, _ = page_context
    login(page)
    page.locator('[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="remove-sauce-labs-bolt-t-shirt"]').click()
    expect(page.locator(".cart_item")).to_have_count(0)


@pytest.mark.regression
def test_reg_06_mobile_viewport_menu_and_cart_visible(page_context):
    page, (browser_name, device_name) = page_context
    if device_name != "Pixel 5":
        pytest.skip("Mobile-only responsive check.")

    login(page)
    expect(page.locator("#react-burger-menu-btn")).to_be_visible()
    expect(page.locator('[data-test="shopping-cart-link"]')).to_be_visible()
