from gemini_service import ask_gemini

response = ask_gemini(
    "Reply with only one word: Hello"
)

print(response)