import pytest
import allure
from pages.login_page import LoginPage  # Импорт класса


@allure.feature("Авторизация")
@allure.story("Успешный логин")
@allure.severity(allure.severity_level.CRITICAL)
class TestLogin:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page) 
        self.login_page.goto()


    @allure.story("Успешный логин")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_login(self):
        self.login_page.login("standard_user", "secret_sauce")
        assert self.login_page.is_inventory_visible()
        assert self.login_page.get_url().endswith("/inventory.html")


    @allure.story("Неверный пароль")  
    @allure.severity(allure.severity_level.NORMAL)  
    def test_invalid_password(self):
        self.login_page.login("standard_user", "wrong_password")
        error_msg = self.login_page.get_error_message()
        assert "Username and password do not match" in error_msg
        assert self.login_page.get_url().endswith("/")


    @allure.story("Заблокированный пользователь")  
    @allure.severity(allure.severity_level.CRITICAL)  
    def test_locked_user(self):
        self.login_page.login("locked_out_user", "secret_sauce")
        error_msg = self.login_page.get_error_message()
        assert "Sorry, this user has been locked out" in error_msg
        assert self.login_page.get_url().endswith("/")


    @allure.story("Пустые поля")  
    @allure.severity(allure.severity_level.MINOR)  
    def test_empty_fields(self):
        self.login_page.login("", "")
        error_msg = self.login_page.get_error_message()
        assert "Username is required" in error_msg
        assert self.login_page.get_url().endswith("/")


    @allure.story("Glitch-пользователь") 
    @allure.severity(allure.severity_level.NORMAL)  
    def test_performance_glitch_user(self):
        self.login_page.login("performance_glitch_user", "secret_sauce")
        assert self.login_page.is_inventory_visible() or self.login_page.page.wait_for_timeout(5000)
        assert self.login_page.get_url().endswith("/inventory.html")
