class BasePage:


    def __init__(self, page):

        self.page = page



    def open_url(self, url):

        self.page.goto(url)



    def screenshot(self, name):

        self.page.screenshot(
            path=f"screenshots/{name}.png"
        )