
from selenium import webdriver
from pathlib import Path

site = Path(__file__).parent / "gym_site"


def test_home_title():

    driver = webdriver.Chrome()

    driver.get((site / "home.html").resolve().as_uri())

    assert driver.title == "YourGym - Home"

    driver.quit()


# Test 2: Check Home Page URL
def test_home_url():

    driver = webdriver.Chrome()

    driver.get((site / "home.html").resolve().as_uri())

    assert driver.current_url.endswith("home.html")

    driver.quit()


# Test 3: Check Home Page Plan Fee
def test_home_shows_plan_fee():

    driver = webdriver.Chrome()

    driver.get((site / "home.html").resolve().as_uri())

    assert "500" in driver.page_source

    driver.quit()


# Test 4: Check Join Page Title
def test_join_title():

    driver = webdriver.Chrome()

    driver.get((site / "join.html").resolve().as_uri())

    assert driver.title == "YourGym - Join"

    driver.quit()


# Test 5: Check Join Page Heading
def test_join_heading_text():

    driver = webdriver.Chrome()

    driver.get((site / "join.html").resolve().as_uri())

    assert "Join Now" in driver.page_source

    driver.quit()

# Test 6: Check Plans Page Title
def test_plans_page_title():

    driver = webdriver.Chrome()

    driver.get((site / "plans.html").resolve().as_uri())

    assert driver.title == "YourGym - Plans"

    driver.quit()