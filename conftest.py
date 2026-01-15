import allure
from playwright.sync_api import Page


def pytest_exception_interact(node, call, report):
    """
    Хук: делает скриншот при падении теста, но не пытается захватить BrowserContext.
    """
    if hasattr(node, "funcargs") and "page" in node.funcargs:
        page: Page = node.funcargs["page"]
        try:
            allure.attach(
                page.screenshot(type="png"),
                name="error_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e}")