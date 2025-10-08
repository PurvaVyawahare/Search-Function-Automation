from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

# Setup Chrome driver
service = Service("C:\\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Open Wikipedia
driver.get("https://www.wikipedia.org/")
driver.maximize_window()
time.sleep(2)


#  Test Case 1: Valid Search

search_box = driver.find_element(By.ID, "searchInput")
search_box.send_keys("Python programming language")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

if "Python (programming language)" in driver.page_source:
    print("Test Case 1 Passed  : Valid search displayed correct results.")
else:
    print("Test Case 1 Failed  : Valid search did not load expected results.")

driver.back()
time.sleep(2)


#  Test Case 2: Empty Search

search_box = driver.find_element(By.ID, "searchInput")
search_box.clear()
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

if "Search results" not in driver.page_source:
    print("Test Case 2 Passed  : Empty search handled properly.")
else:
    print("Test Case 2 Failed  : Empty search should not return results.")

driver.back()
time.sleep(2)

#  Test Case 3: Invalid Search Term

search_box = driver.find_element(By.ID, "searchInput")
search_box.clear()
search_box.send_keys("asldkjfhgqweoiruty")  # nonsense word
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

if "Search results" in driver.page_source and "may refer to" not in driver.page_source:
    print("Test Case 3 Passed  : Invalid search shows no relevant results.")
else:
    print("Test Case 3 Failed  : Invalid search not handled correctly.")

driver.back()
time.sleep(2)


#  Test Case 4: Case Sensitivity Check

search_box = driver.find_element(By.ID, "searchInput")
search_box.clear()
search_box.send_keys("pYtHoN PrOgRaMmInG LaNgUaGe")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

if "Python (programming language)" in driver.page_source:
    print("Test Case 4 Passed  : Search is case-insensitive as expected.")
else:
    print("Test Case 4 Failed  : Case-insensitive search failed.")

driver.back()
time.sleep(2)

# Test Case 5: Language Selection before Search

search_box = driver.find_element(By.ID, "searchInput")
search_box.clear()
driver.find_element(By.ID, "searchLanguage").send_keys("Deutsch")  # switch to German
search_box.send_keys("Berlin")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

if "Berlin" in driver.page_source:
    print("Test Case 5 Passed  : Search works correctly in another language (German).")
else:
    print("Test Case 5 Failed  : Language-specific search did not work properly.")

# Close browser
time.sleep(2)
driver.quit()
