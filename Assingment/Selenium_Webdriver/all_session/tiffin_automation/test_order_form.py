from selenium.webdriver.common.by import By


def test_fill_name(shared_browser, site_url):
    shared_browser.get(site_url + "/order.html")

    name_field = shared_browser.find_element(By.ID, "customer_name")
    name_field.send_keys("Meera Shah")

    assert name_field.get_attribute("value") == "Meera Shah"

def test_fill_phone_and_note(shared_browser, site_url):

    shared_browser.get(site_url + "/order.html")

    phone_field = shared_browser.find_element(By.NAME, "phone")
    phone_field.send_keys("9000000001")

    note_field = shared_browser.find_element(By.CLASS_NAME, "meal-note")
    note_field.send_keys("Less spice, no onion")

    assert phone_field.get_attribute("value") == "9000000001"
    assert note_field.get_attribute("value") == "Less spice, no onion"

def test_form_element_counts(shared_browser, site_url):

    shared_browser.get(site_url + "/order.html")

    inputs = shared_browser.find_elements(By.TAG_NAME, "input")
    textareas = shared_browser.find_elements(By.TAG_NAME, "textarea")
    buttons = shared_browser.find_elements(By.TAG_NAME, "button")

    assert len(inputs) == 2
    assert len(textareas) == 1
    assert len(buttons) == 1

    heading = shared_browser.find_element(By.TAG_NAME, "h1")

    assert heading.text == "Place Your Order"