import pytest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="module")
def site_url():
    site = Path(__file__).parent / "society_site"
    return site.resolve().as_uri()


@pytest.fixture(scope="session")
def shared_browser():
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    print("Browser started")

    yield driver

    driver.quit()

    print("Browser closed")