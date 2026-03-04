# selenium_upload.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()  # Make sure chromedriver is in PATH
driver.get("https://example.com/form")

# Fill the form
driver.find_element(By.NAME, "username").send_keys("Ayesha")
driver.find_element(By.NAME, "file").send_keys("C:/path/to/file.pdf")
driver.find_element(By.ID, "submit").click()

time.sleep(5)  # wait to see submission
driver.quit()