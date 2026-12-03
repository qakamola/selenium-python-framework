"""Inventory / cart tests for SauceDemo."""
import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_add_item_to_cart_updates_badge(logged_in_driver):
    page = InventoryPage(logged_in_driver)
    page.add_to_cart("sauce-labs-backpack")
    assert page.cart_count() == 1


@pytest.mark.regression
def test_add_multiple_items_to_cart(logged_in_driver):
    page = InventoryPage(logged_in_driver)
    page.add_to_cart("sauce-labs-backpack")
    page.add_to_cart("sauce-labs-bike-light")
    assert page.cart_count() == 2


@pytest.mark.regression
def test_inventory_lists_six_products(logged_in_driver):
    page = InventoryPage(logged_in_driver)
    assert len(page.item_names()) == 6
    assert all(price > 0 for price in page.item_prices())
