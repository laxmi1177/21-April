import pytest

@pytest.mark.regression
@pytest.mark.parametrize(
    "page_file, expected_title, expected_text",
    [
        ("menu.html", "YourTiffin - Menu", "Gujarati Thali"),
        ("order.html", "YourTiffin - Order", "Place Your Order"),
        ("contact.html", "YourTiffin - Contact", "Navsari"),

        pytest.param(
            "offers.html",
            "YourTiffin - Offers",
            "Special Offers",
            marks=pytest.mark.xfail(reason="offers page not built yet")
        )
    ],
    ids=["menu-page", "order-page", "contact-page", "offers-page"]
)
def test_page_content(shared_browser, site_url, page_file, expected_title, expected_text):

    shared_browser.get(site_url + "/" + page_file)

    assert shared_browser.title == expected_title
    assert expected_text in shared_browser.page_source

@pytest.mark.skip(reason="payment page planned for later")
def test_payment_page():
    assert True

def test_order_journey(shared_browser, site_url):

    # Open Menu Page
    shared_browser.get(site_url + "/menu.html")

    # Click Order Now link
    order_link = shared_browser.find_element(By.LINK_TEXT, "Order Now")
    order_link.click()

    # Fill Customer Name
    name_field = shared_browser.find_element(By.ID, "customer_name")
    name_field.send_keys("Meera Shah")

    # Fill Phone Number
    phone_field = shared_browser.find_element(By.NAME, "phone")
    phone_field.send_keys("9000000001")

    # Click Back to Menu
    back_link = shared_browser.find_element(By.LINK_TEXT, "Back to Menu")
    back_link.click()

    # Verify Menu Page Title
    assert shared_browser.title == "YourTiffin - Menu"