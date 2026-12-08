
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

# Start Chrome browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open home.html file
file_path = os.path.abspath("gym_site/home.html")
driver.get("file:///" + file_path.replace("\\", "/"))

# Print page title
print("Page Title:", driver.title)

# Close browser
driver.quit()
