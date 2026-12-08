from selenium import webdriver
from pathlib import Path

site = Path(__file__).parent / "gym_site"


def test_home_links_to_plans():

    driver = webdriver.Chrome()

    driver.get((site / "home.html").resolve().as_uri())

    assert 'plans.html' in driver.page_source

    driver.quit()