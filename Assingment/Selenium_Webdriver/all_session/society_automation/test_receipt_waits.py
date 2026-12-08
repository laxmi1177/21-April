
# import time
# from selenium.webdriver.common.by import By


# def test_receipt_with_sleep(shared_browser, site_url):

#     # Open receipt page
#     shared_browser.get(site_url + "/receipt.html")

#     # Find and click Generate Receipt button
#     button = shared_browser.find_element(By.ID, "gen_receipt")
#     button.click()

#     # Wait for 5 seconds
#     time.sleep(5)

#     # Find receipt message
#     receipt = shared_browser.find_element(By.ID, "receipt_msg")

#     # Verify receipt message
#     assert receipt.text == "Receipt ready for flat A101"


# import time
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


# def test_receipt_with_sleep(shared_browser, site_url):

#     shared_browser.get(site_url + "/receipt.html")

#     button = shared_browser.find_element(By.ID, "gen_receipt")
#     button.click()

#     time.sleep(5)

#     receipt = shared_browser.find_element(By.ID, "receipt_msg")

#     assert receipt.text == "Receipt ready for flat A101"

# # session 9 - task 2-----------------------------------------------------------
# def test_receipt_explicit_wait(shared_browser, site_url):

#     shared_browser.get(site_url + "/receipt.html")

#     button = shared_browser.find_element(By.ID, "gen_receipt")

#     start_time = time.time()

#     button.click()

#     receipt = WebDriverWait(shared_browser, 10).until(
#         EC.visibility_of_element_located((By.ID, "receipt_msg"))
#     )

#     end_time = time.time()

#     print("Time taken:", round(end_time - start_time, 2), "seconds")

#     assert receipt.text == "Receipt ready for flat A101"


# # session 9 - task 3-----------------------------------------------------------


# def test_receipt_implicit_wait(shared_browser, site_url):

#     # Open receipt page
#     shared_browser.get(site_url + "/receipt.html")

#     # Set implicit wait to 10 seconds
#     shared_browser.implicitly_wait(10)

#     # Find and click button
#     button = shared_browser.find_element(By.ID, "gen_receipt")
#     button.click()

#     # Find receipt message
#     receipt = shared_browser.find_element(By.ID, "receipt_msg")

#     # Reset implicit wait to 0
#     shared_browser.implicitly_wait(0)

#     # Verify receipt text
#     assert receipt.text == "Receipt ready for flat A101"



from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


# Test 1: Explicit Wait
def test_receipt_explicit_wait(shared_browser, site_url):

    shared_browser.get(site_url + "/receipt.html")

    button = shared_browser.find_element(By.ID, "gen_receipt")

    import time
    start_time = time.time()

    button.click()

    receipt = WebDriverWait(shared_browser, 10).until(
        EC.visibility_of_element_located((By.ID, "receipt_msg"))
    )

    end_time = time.time()

    print("Time taken:", round(end_time - start_time, 2), "seconds")

    assert receipt.text == "Receipt ready for flat A101"


# Test 2: Implicit Wait
def test_receipt_implicit_wait(shared_browser, site_url):

    shared_browser.get(site_url + "/receipt.html")

    shared_browser.implicitly_wait(10)

    button = shared_browser.find_element(By.ID, "gen_receipt")
    button.click()

    receipt = shared_browser.find_element(By.ID, "receipt_msg")

    shared_browser.implicitly_wait(0)

    assert receipt.text == "Receipt ready for flat A101"


# Test 3: Fluent Wait
def test_receipt_fluent_wait(shared_browser, site_url):

    shared_browser.get(site_url + "/receipt.html")

    button = shared_browser.find_element(By.ID, "gen_receipt")
    button.click()

    receipt_ready = WebDriverWait(
        shared_browser,
        10,
        poll_frequency=0.5,
        ignored_exceptions=[NoSuchElementException]
    ).until(
        EC.text_to_be_present_in_element(
            (By.ID, "receipt_msg"),
            "A101"
        )
    )

    assert receipt_ready == True
