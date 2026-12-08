
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_select_college_by_text(shared_browser, site_url):

    # Open fest registration page
    shared_browser.get(site_url + "/register.html")

    # Find college dropdown
    college_dropdown = shared_browser.find_element(By.ID, "college")

    # Create Select object
    college = Select(college_dropdown)

    # Select college by visible text
    college.select_by_visible_text("Green Valley College")

    # Get selected college text
    selected_college = college.first_selected_option.text

    print("Selected College:", selected_college)

    # Verify selected college
    assert selected_college == "Green Valley College"


# session 10 - task 2-------------------------------------------\


def test_select_college_by_value_and_index(shared_browser, site_url):

    # Open registration page
    shared_browser.get(site_url + "/register.html")

    # Find college dropdown
    college_dropdown = shared_browser.find_element(By.ID, "college")

    # Create Select object
    college = Select(college_dropdown)

    # Select third college using value
    college.select_by_value("c3")

    # Get selected college text
    selected_college = college.first_selected_option.text

    print("Selected College by Value:", selected_college)

    # Verify third college
    assert selected_college == "Royal Star College"

    # Select first college using index
    college.select_by_index(0)

    # Get selected college text again
    selected_college = college.first_selected_option.text

    print("Selected College by Index:", selected_college)

    # Verify first college
    assert selected_college == "Sunrise College"



# session 10 - task 3-------------------------------------------\


def test_events_multi_select(shared_browser, site_url):

    # Open registration page
    shared_browser.get(site_url + "/register.html")

    # Find events dropdown
    events_dropdown = shared_browser.find_element(By.ID, "events")

    # Create Select object
    events = Select(events_dropdown)

    # Check multiple select
    assert events.is_multiple == True

    # Select first event by visible text
    events.select_by_visible_text("Dance Competition")

    # Select second event by visible text
    events.select_by_visible_text("Singing Competition")

    # Select third event by index
    events.select_by_index(2)

    # Get all selected options
    selected_events = events.all_selected_options

    print("Selected Events:")

    for event in selected_events:
        print(event.text)

    # Check total selected events
    assert len(selected_events) == 3

    # Deselect all events
    events.deselect_all()

    # Check selected events after deselection
    selected_events = events.all_selected_options

    assert len(selected_events) == 0

    print("All events deselected successfully")

# session 10 - task 4-------------------------------------------\


def test_toggle_options(shared_browser, site_url):

    # Open registration page
    shared_browser.get(site_url + "/register.html")

    # Find hostel checkbox
    hostel = shared_browser.find_element(By.ID, "need_hostel")

    # Select hostel only if not already selected
    if not hostel.is_selected():
        hostel.click()

    # Find meal checkbox
    meal = shared_browser.find_element(By.ID, "need_meal")

    # Unselect meal
    if meal.is_selected():
        meal.click()

    # Find Medium radio button
    medium = shared_browser.find_element(
        By.CSS_SELECTOR,
        "input[name='tshirt'][value='M']"
    )

    # Select Medium
    medium.click()

    # Verify all three selections
    assert hostel.is_selected() == True
    assert meal.is_selected() == False
    assert medium.is_selected() == True
