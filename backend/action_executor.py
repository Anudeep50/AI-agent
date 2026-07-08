from browser import Browser


class ActionExecutor:

    def __init__(self, browser: Browser):
        self.browser = browser

    def execute(self, actions, page):

        for action in actions:

            if action["action"] == "fill":

                index = action["index"]

                value = action["value"]

                success = self.browser.fill_visible_input(
                    page["inputs"][index],
                    value
                )

                print(
                    f"Filled Input {index} -> {success}"
                )