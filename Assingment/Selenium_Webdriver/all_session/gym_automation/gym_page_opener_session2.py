
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pathlib import Path

def open_page(file_name):
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    url = Path("gym_site", file_name).resolve().as_uri()
    driver.get(url)

    print("Page Title:", driver.title)

    driver.quit()


open_page("home.html")
open_page("join.html")
