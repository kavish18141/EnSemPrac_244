from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("file:///C:/Users/sit.lab1/Downloads/Devops-CA2-main/Devops-CA2-main/StudentFeedbackProject/index.html")

# Fill form
driver.find_element(By.ID, "studentName").send_keys("Alice")
driver.find_element(By.ID, "email").send_keys("alice@example.com")
driver.find_element(By.ID, "mobile").send_keys("9876543210")
driver.find_element(By.ID, "department").send_keys("Computer Science")
driver.find_element(By.XPATH, "//input[@value='Female']").click()
driver.find_element(By.ID, "feedback").send_keys("This is a great form and I really enjoyed filling it out for testing.")

# Submit
driver.find_element(By.ID, "submitBtn").click()
time.sleep(1)

# Check success
assert driver.find_element(By.ID, "successBanner").is_displayed()
print("Test passed!")
driver.quit()

