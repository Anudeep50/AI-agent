from playwright.sync_api import TimeoutError


class Navigation:

    SAFE_BUTTONS = [
        "next",
        "continue",
        "save and continue",
        "proceed",
        "review"
    ]

    STOP_BUTTONS = [
        "submit",
        "apply",
        "finish",
        "complete application",
        "send application"
    ]

    def __init__(self, browser):
        self.browser = browser

    def go_next(self):

        buttons = self.browser.page.locator("button")

        count = buttons.count()

        for i in range(count):

            button = buttons.nth(i)

            try:

                text = button.inner_text().strip().lower()

                if any(stop in text for stop in self.STOP_BUTTONS):

                    print("\n🛑 Final Submit detected.")
                    print("Stopping automation.\n")

                    return False

                if any(ok in text for ok in self.SAFE_BUTTONS):

                    print(f"\n➡ Clicking '{text}'\n")

                    button.scroll_into_view_if_needed()

                    button.click()

                    self.browser.page.wait_for_load_state("networkidle")

                    return True

            except TimeoutError:
                pass

            except Exception:
                pass

        print("\nNo Next button found.\n")

        return False