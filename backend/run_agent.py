from browser import Browser
from profile_loader import load_profile
from job_agent import JobAgent


browser = Browser()

job_url = input("Enter Job URL: ")

browser.open(job_url)

browser.wait(3)

profile = load_profile()

agent = JobAgent(browser, profile)

agent.run()

browser.wait(20)

browser.close()