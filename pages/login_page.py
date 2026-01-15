from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator(".error-message-container")
        self.inventory_title = page.locator(".title")

    def goto(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_prepared()

    def login_prepared(self):
        # Для performance_glitch_user — добавляем ожидание
        self.login_button.click()
        self.page.wait_for_timeout(2000)  # Задержка для glitch-юзера

    def get_error_message(self) -> str:
        return self.error_message.text_content() if self.error_message.is_visible() else ""

    def is_inventory_visible(self) -> bool:
        return self.inventory_title.is_visible()

    def get_url(self) -> str:
        return self.page.url
