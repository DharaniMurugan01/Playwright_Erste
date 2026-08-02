import pytest

from utils.browser_setup import BrowserSetup


@pytest.fixture(scope="function")
def page(request):
    browser_setup = BrowserSetup()

    browser, context, page = browser_setup.launch_browser()

    # Stash for the failure-screenshot hook below
    request.node._browser_setup = browser_setup
    request.node._browser = browser
    request.node._context = context

    yield page

    browser_setup.close_browser(browser, context)


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Automatically capture a screenshot when a test fails.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page_fixture = item.funcargs.get("page")
        if page_fixture:
            screenshot_path = f"artifacts/screenshots/FAILED_{item.name}.png"
            page_fixture.screenshot(path=screenshot_path)
