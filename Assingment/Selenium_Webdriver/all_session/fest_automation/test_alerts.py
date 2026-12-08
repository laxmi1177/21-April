
from selenium.webdriver.common.by import By


def test_simple_alert(shared_browser, site_url):

    # Open alerts page
    shared_browser.get(site_url + "/alerts.html")

    # Find and click button
    button = shared_browser.find_element(By.ID, "btn_alert")
    button.click()

    # Switch to JavaScript alert
    alert = shared_browser.switch_to.alert

    # Verify alert text
    assert alert.text == "Registration saved"

    # Accept alert
    alert.accept()

from selenium.webdriver.common.by import By


def test_simple_alert(shared_browser, site_url):
    shared_browser.get(site_url + "/alerts.html")

    button = shared_browser.find_element(By.ID, "btn_alert")
    button.click()

    alert = shared_browser.switch_to.alert

    assert alert.text == "Registration saved"

    alert.accept()


def test_confirm_accept(shared_browser, site_url):
    shared_browser.get(site_url + "/alerts.html")

    button = shared_browser.find_element(By.ID, "btn_confirm")
    button.click()

    alert = shared_browser.switch_to.alert

    assert alert.text == "Cancel your registration?"

    alert.accept()

    result = shared_browser.find_element(By.ID, "result")
    assert result.text == "Cancelled"

# session11 - task-2------------------------------
def test_confirm_dismiss(shared_browser, site_url):
    shared_browser.get(site_url + "/alerts.html")

    button = shared_browser.find_element(By.ID, "btn_confirm")
    button.click()

    alert = shared_browser.switch_to.alert

    assert alert.text == "Cancel your registration?"

    alert.dismiss()

    result = shared_browser.find_element(By.ID, "result")
    assert result.text == "Kept"


# session11 - task-3------------------------------

def test_prompt_roll_number(shared_browser, site_url):
    shared_browser.get(site_url + "/alerts.html")

    button = shared_browser.find_element(By.ID, "btn_prompt")
    button.click()

    alert = shared_browser.switch_to.alert

    alert.send_keys("22CE101")
    alert.accept()

    result = shared_browser.find_element(By.ID, "result")

    assert result.text == "Roll: 22CE101"