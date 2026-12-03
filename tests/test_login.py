"""Login tests for SauceDemo."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import LOCKED_USER, PASSWORD, STANDARD_USER


@pytest.mark.smoke
def test_standard_user_can_login(driver):
    LoginPage(driver).open_login().login(STANDARD_USER, PASSWORD)
    assert InventoryPage(driver).title() == "Products"


@pytest.mark.regression
def test_locked_out_user_sees_error(driver):
    page = LoginPage(driver).open_login()
    page.login(LOCKED_USER, PASSWORD)
    assert "locked out" in page.error_text()


@pytest.mark.regression
def test_wrong_password_shows_error(driver):
    page = LoginPage(driver).open_login()
    page.login(STANDARD_USER, "wrong_password")
    assert "do not match" in page.error_text()


@pytest.mark.regression
@pytest.mark.parametrize("username,password", [("", PASSWORD), (STANDARD_USER, ""), ("", "")])
def test_empty_credentials_show_error(driver, username, password):
    page = LoginPage(driver).open_login()
    page.login(username, password)
    assert "is required" in page.error_text()
