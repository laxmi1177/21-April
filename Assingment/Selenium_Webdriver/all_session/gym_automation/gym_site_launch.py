
# import time

# from selenium import webdriver
# from pathlib import Path

# driver = webdriver.Chrome()

# url = Path("gym_site/home.html").resolve().as_uri()
# time.sleep(10)
# driver.get(url)


from selenium import webdriver
from pathlib import Path
import time

driver = webdriver.Chrome()

home_url = Path("gym_site/home.html").resolve().as_uri()
join_url = Path("gym_site/join.html").resolve().as_uri()

start_time = time.time()

for round_number in range(1, 6):

    driver.get(home_url)
    time.sleep(2)

    driver.get(join_url)
    time.sleep(2)

    print("Round", round_number, "done")

end_time = time.time()

total_time = end_time - start_time

print("Total time taken:", total_time, "seconds")

driver.quit()
