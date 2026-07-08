import json

from browser import Browser

browser = Browser()

browser.open("https://www.linkedin.com")

browser.wait(3)

inputs = browser.get_inputs()

print(json.dumps(inputs, indent=4))

browser.wait(5)

browser.close()