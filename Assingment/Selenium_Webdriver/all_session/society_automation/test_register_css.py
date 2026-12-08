from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.common.by import By

def test_due_count(shared_browser, site_url):

    shared_browser.get(site_url + "/register.html")

    due_flats = shared_browser.find_elements(
        By.CSS_SELECTOR,
        "td.status.due"
    )

    assert len(due_flats) == 2



def test_owner_by_css_prefix(shared_browser, site_url):

    shared_browser.get(site_url + "/register.html")

    owner = shared_browser.find_element(
        By.CSS_SELECTOR,
        "tr[id^='row-B203'] td:nth-child(2)"
    )

    assert owner.text == "Karan Mehta"

def test_amount_relative_xpath(shared_browser, site_url):

    shared_browser.get(site_url + "/register.html")

    amount = shared_browser.find_element(
        By.XPATH,
        "//td[text()='B203']/following-sibling::td[2]"
    )

    assert amount.text == "₹2,500"

@pytest.mark.xfail(reason="absolute XPath breaks when rows are added")
def test_amount_absolute_xpath(shared_browser, site_url):

    shared_browser.get(site_url + "/register.html")

    amount = shared_browser.find_element(
        By.XPATH,
        "PASTE_YOUR_COPIED_XPATH_HERE"
    )

    assert amount.text == "₹2,500"