from question_answer import QuestionAnswer


class QuestionHandler:

    def __init__(self, browser):

        self.browser = browser
        self.ai = QuestionAnswer()

    def answer_questions(self, page):

        for textarea in page["textareas"]:

            if not textarea["visible"]:
                continue

            question = (
                textarea.get("placeholder")
                or textarea.get("ariaLabel")
                or textarea.get("name")
                or "Tell us about yourself"
            )

            print(f"\nAI Question Found:\n{question}\n")

            answer = self.ai.answer(question)

            print(answer)

            self.browser.fill_textarea(
                textarea["index"],
                answer
            )