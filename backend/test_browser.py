from browser import Browser

browser = Browser()

browser.open("https://google.com")

browser.wait(5)

browser.close()