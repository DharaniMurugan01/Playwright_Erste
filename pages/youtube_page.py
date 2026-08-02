from pages.base_page import BasePage


class YoutubePage(BasePage):

    def open_youtube(self):
        self.open_url(
            "https://www.youtube.com/"
        )
    def get_title(self):
        return self.page.title()