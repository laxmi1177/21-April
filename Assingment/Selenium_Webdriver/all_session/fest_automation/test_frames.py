from selenium.webdriver.common.by import By


def test_venue_frame(shared_browser, site_url):

    shared_browser.get(site_url + "/venue.html")

    # Switch into iframe
    shared_browser.switch_to.frame("venue_frame")

    # Find and verify venue name
    venue = shared_browser.find_element(By.ID, "venue_name")

    assert venue.text == "Sunshine Convention Hall"

    # Switch back to main page
    shared_browser.switch_to.default_content()

    # Verify main page heading
    heading = shared_browser.find_element(By.TAG_NAME, "h1")

    assert heading.text == "Venue Details"