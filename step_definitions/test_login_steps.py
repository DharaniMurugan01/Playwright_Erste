from pytest_bdd import scenarios, given, when, then

from pages.base_page import BasePage
from pages.login_page import LoginPage
# Feature file location
scenarios("../features/tricentis_login.feature")



@given('I open the Tricentis login page')
def open_login_page(page):

    base = BasePage(page)

    base.open_url(
        "https://demowebshop.tricentis.com/"
    )



@when('I click on the signin button')
def click_login(page):

    login = LoginPage(page)

    login.click_login()



@when('I enter valid email')
def enter_email(page):

    login = LoginPage(page)

    login.enter_email(
        "dharani@1234gmail.com"
    )



@when('I enter valid password')
def enter_password(page):

    login = LoginPage(page)

    login.enter_password(
        "dharani1234"
    )



@when('I click on the login button')
def click_submit(page):

    login = LoginPage(page)

    login.click_submit()



@then('I should be successfully logged into the application')
def verify_login(page):

    login = LoginPage(page)

    login.verify_login()