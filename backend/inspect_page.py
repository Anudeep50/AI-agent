from browser import Browser

browser = Browser()

browser.open(input("URL: "))

browser.wait(5)

html = browser.get_html()

with open("page.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Saved page.html")

browser.wait(2)

browser.close()