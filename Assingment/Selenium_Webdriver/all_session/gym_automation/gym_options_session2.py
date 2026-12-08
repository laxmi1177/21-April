
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pathlib import Path

options = webdriver.ChromeOptions()

options.add_argument("--window-size=900,600")
options.add_argument("--incognito")

service = Service(ChromeDriverManager().install())

driver = webdriver.Chrome(service=service, options=options)

url = Path("gym_site/home.html").resolve().as_uri()

driver.get(url)

print("Page Title:", driver.title)

print("Window Size:", driver.get_window_size())

driver.quit()
