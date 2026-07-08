import json

from browser import Browser
from page_analyzer import PageAnalyzer

browser = Browser()

# You can replace this with any job website later
browser.open("https://www.linkedin.com/login")

browser.wait(3)

analyzer = PageAnalyzer(browser)

page_data = analyzer.analyze()

print(json.dumps(page_data, indent=4))

browser.wait(5)

browser.close()