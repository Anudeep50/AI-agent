from auto_fill import AutoFill
from question_handler import QuestionHandler
from navigation import Navigation
from page_analyzer import PageAnalyzer


class JobAgent:

    def __init__(self, browser, profile):

        self.browser = browser
        self.profile = profile

        self.analyzer = PageAnalyzer(browser)
        self.autofill = AutoFill(browser, profile)
        self.questions = QuestionHandler(browser)
        self.navigation = Navigation(browser)

    def run(self):

        page_number = 1

        while True:

            print(f"\n==============================")
            print(f"PAGE {page_number}")
            print(f"==============================\n")

            page = self.analyzer.analyze()

            print("Auto Filling...")
            self.autofill.fill(page)

            print("\nUploading Resume...")
            self.browser.upload_file("resume.pdf")

            print("\nAnswering Questions...")
            self.questions.answer_questions(page)

            print("\nTrying Next...")

            moved = self.navigation.go_next()

            if not moved:

                print("\nAutomation Finished.\n")

                break

            self.browser.wait(3)

            page_number += 1