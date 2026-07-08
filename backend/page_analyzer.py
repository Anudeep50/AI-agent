from browser import Browser


class PageAnalyzer:

    def __init__(self, browser: Browser):
        self.browser = browser

    def analyze(self):

        return {
            "title": self.browser.get_title(),
            "inputs": self.browser.get_inputs(),
            "textareas": self.browser.get_textareas(),
            "buttons": self.browser.get_buttons(),
            "selects": self.browser.get_selects()
        }