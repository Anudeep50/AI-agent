from gemini_service import ask_gemini


class QuestionAnswer:

    def answer(self, question):

        prompt = f"""
You are helping a QA Engineer fill a job application.

Answer professionally.

Question:

{question}

Answer in less than 120 words.
"""

        return ask_gemini(prompt)