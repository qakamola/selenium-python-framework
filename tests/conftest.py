"""Shared pytest fixtures."""
import pytest

from pages.login_page import LoginPage
from utils.config import PASSWORD, STANDARD_USER
from utils.driver_factory import create_driver


@pytest.fixture
def driver():
    drv = create_driver()
    yield drv
    drv.quit()


@pytest.fixture
def logged_in_driver(driver):
    page = LoginPage(driver).open_login()
    page.login(STANDARD_USER, PASSWORD)
    return driver
