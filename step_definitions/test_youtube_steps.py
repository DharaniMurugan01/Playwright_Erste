from pytest_bdd import scenarios, given, when, then
import sys
import os
sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
from pages.youtube_page import YoutubePage
from utils.browser_setup import BrowserSetup
scenarios("../features/youtube.feature")

browser_setup = BrowserSetup()
browser, context, page = browser_setup.launch_browser()
youtube = YoutubePage(page)

@given("I open the Youtube website")
def open_youtube():
    youtube.open_youtube()


@when("I check the page title")
def check_title():
    global title
    title = youtube.get_title()


@then("the title should contain YouTube")
def verify_title():
    assert "YouTube" in title
    youtube.screenshot(
        "youtube_title"
    )
    browser_setup.close_browser(
        browser,
        context
    )