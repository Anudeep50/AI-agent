from gemini_service import ask_gemini
from browser import Browser

browser = Browser()

browser.open("https://amazon.jobs")

browser.wait(3)

title = browser.get_title()

html = browser.get_html()

prompt = f"""
Website title:

{title}

Tell me in one sentence what this website is.
"""

response = ask_gemini(prompt)

print(response)

browser.wait(5)

browser.close()