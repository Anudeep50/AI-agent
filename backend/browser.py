from playwright.sync_api import sync_playwright


class Browser:

    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.page = self.browser.new_page()

    # -------------------------
    # Navigation
    # -------------------------

    def open(self, url):
        self.page.goto(url)

    def wait(self, seconds=2):
        self.page.wait_for_timeout(seconds * 1000)

    # -------------------------
    # Basic Actions
    # -------------------------

    def click(self, selector):
        locator = self.page.locator(selector).first
        locator.scroll_into_view_if_needed()
        locator.click()

    def type(self, selector, text):
        locator = self.page.locator(selector).first
        locator.scroll_into_view_if_needed()
        locator.fill(text)

    # -------------------------
    # Smart Fill Methods
    # -------------------------

    def fill_visible_input(self, input_info, value):

        locator = self.page.locator("input").nth(input_info["index"])

        try:
            if locator.is_visible():
                locator.scroll_into_view_if_needed()
                locator.fill(str(value))
                return True
        except Exception:
            pass

        return False

    def fill_textarea(self, index, text):

        locator = self.page.locator("textarea").nth(index)

        try:
            if locator.is_visible():
                locator.scroll_into_view_if_needed()
                locator.fill(str(text))
                return True
        except Exception:
            pass

        return False

    def upload_file(self, file_path):

        file_inputs = self.page.locator("input[type='file']")

        count = file_inputs.count()

        for i in range(count):

            locator = file_inputs.nth(i)

            try:
                locator.set_input_files(file_path)
                print(f"✅ Resume uploaded using input {i}")
                return True

            except Exception:
                continue

        print("❌ No file upload field found.")
        return False

    # -------------------------
    # Page Information
    # -------------------------

    def get_title(self):
        return self.page.title()

    def get_html(self):
        return self.page.content()

    def screenshot(self, path="page.png"):
        self.page.screenshot(path=path)

    # -------------------------
    # Form Elements
    # -------------------------

    def get_inputs(self):

        inputs = self.page.locator("input")

        result = []

        for i in range(inputs.count()):

            element = inputs.nth(i)

            try:
                result.append({
                    "index": i,
                    "tag": "input",
                    "type": element.get_attribute("type"),
                    "id": element.get_attribute("id"),
                    "name": element.get_attribute("name"),
                    "placeholder": element.get_attribute("placeholder"),
                    "ariaLabel": element.get_attribute("aria-label"),
                    "required": element.get_attribute("required"),
                    "visible": element.is_visible()
                })
            except Exception:
                pass

        return result

    def get_textareas(self):

        textareas = self.page.locator("textarea")

        result = []

        for i in range(textareas.count()):

            element = textareas.nth(i)

            try:
                result.append({
                    "index": i,
                    "tag": "textarea",
                    "id": element.get_attribute("id"),
                    "name": element.get_attribute("name"),
                    "placeholder": element.get_attribute("placeholder"),
                    "ariaLabel": element.get_attribute("aria-label"),
                    "required": element.get_attribute("required"),
                    "visible": element.is_visible()
                })
            except Exception:
                pass

        return result

    def get_selects(self):

        selects = self.page.locator("select")

        result = []

        for i in range(selects.count()):

            element = selects.nth(i)

            try:
                result.append({
                    "index": i,
                    "tag": "select",
                    "id": element.get_attribute("id"),
                    "name": element.get_attribute("name"),
                    "visible": element.is_visible()
                })
            except Exception:
                pass

        return result

    def get_buttons(self):

        buttons = self.page.locator("button")

        result = []

        for i in range(buttons.count()):

            element = buttons.nth(i)

            try:
                result.append({
                    "index": i,
                    "text": element.inner_text(),
                    "id": element.get_attribute("id"),
                    "type": element.get_attribute("type"),
                    "visible": element.is_visible()
                })
            except Exception:
                pass

        return result

    # -------------------------
    # Close Browser
    # -------------------------

    def close(self):
        self.browser.close()
        self.playwright.stop()