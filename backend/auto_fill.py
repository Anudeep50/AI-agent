from field_matcher import FieldMatcher


class AutoFill:

    def __init__(self, browser, profile):
        self.browser = browser
        self.matcher = FieldMatcher(profile)

    def fill(self, page):

        for field in page["inputs"]:

            value = self.matcher.get_value(field)

            if value:

                print(f"Filling {field['index']} -> {value}")

                self.browser.fill_visible_input(
                    field,
                    value
                )