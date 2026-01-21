from playwright.sync_api import Page


def test_has_title(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator('[data-test="username"]').type("standard_user")
    page.locator('[data-test="password"]').type("secret_sauce")
    page.locator('[data-test="login-button"]').click()