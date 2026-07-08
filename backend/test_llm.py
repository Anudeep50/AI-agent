from dotenv import load_dotenv

load_dotenv()

from llm import ask_llm

print(
    ask_llm(
        "Say Hello in one sentence."
    )
)