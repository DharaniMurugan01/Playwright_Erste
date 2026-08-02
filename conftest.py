import pytest

from utils.browser_setup import BrowserSetup


@pytest.fixture(scope="function")
def page():

    browser_setup = BrowserSetup()

    browser, context, page = (
        browser_setup.launch_browser()
    )

    yield page


    browser_setup.close_browser(
        browser,
        context
    )