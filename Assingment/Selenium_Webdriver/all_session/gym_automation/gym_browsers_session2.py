
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager

import os

# Get join.html file path
file_path = os.path.abspath("gym_site/join.html")
url = "file:///" + file_path.replace("\\", "/")


# Open in Chrome
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.get(url)

print("Browser Name:", driver.name)
print("Page Title:", driver.title)

driver.quit()


# Open in Edge
driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))

driver.get(url)

print("Browser Name:", driver.name)
print("Page Title:", driver.title)

driver.quit()
