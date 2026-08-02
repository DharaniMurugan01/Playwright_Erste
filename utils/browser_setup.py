from playwright.sync_api import sync_playwright
import os


class BrowserSetup:

    def __init__(self):

        os.makedirs("screenshots", exist_ok=True)
        os.makedirs("videos", exist_ok=True)
        os.makedirs("traces", exist_ok=True)
        os.makedirs("downloads", exist_ok=True)

        self.playwright = sync_playwright().start()


    def launch_browser(self):

        browser = self.playwright.chromium.launch(
            headless=True,
            slow_mo=500
        )

        context = browser.new_context(
            viewport={"width": 1366, "height": 768},
            record_video_dir="videos/",
            accept_downloads=True
        )

        context.tracing.start(
            screenshots=True,
            snapshots=True,
            sources=True
        )

        page = context.new_page()

        return browser, context, page


    def close_browser(self, browser, context):

        context.tracing.stop(
            path="traces/trace.zip"
        )

        context.close()
        browser.close()

        self.playwright.stop()