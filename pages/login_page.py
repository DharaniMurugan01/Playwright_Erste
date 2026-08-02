from playwright.sync_api import expect


class LoginPage:

    def __init__(self, page):

        self.page = page

        # Login page locators
        self.email = "#Email"
        self.password = "#Password"

        self.login_link = ".ico-login"

        self.submit_login = (
            "//input[contains(@class,'login-button')]"
        )

        # After successful login
        self.logout_link = ".ico-logout"


    def click_login(self):

        self.page.locator(
            self.login_link
        ).click()


    def enter_email(self, email):

        self.page.locator(
            self.email
        ).fill(email)


    def enter_password(self, password):

        self.page.locator(
            self.password
        ).fill(password)


    def click_submit(self):

        self.page.locator(
            self.submit_login
        ).click()


    def verify_login(self):

        expect(
            self.page.locator(
                self.logout_link
            )
        ).to_be_visible()