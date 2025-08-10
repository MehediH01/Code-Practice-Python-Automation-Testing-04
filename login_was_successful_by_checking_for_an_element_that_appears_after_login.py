from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Set up the WebDriver
driver = webdriver.Chrome()  # Ensure ChromeDriver is installed and in PATH

# Open OrangeHRM demo site
driver.get("https://opensource-demo.orangehrmlive.com/")

# Log in
username_input = driver.find_element(By.ID, "txtUsername")
password_input = driver.find_element(By.ID, "txtPassword")
login_button = driver.find_element(By.ID, "btnLogin")

username_input.send_keys("Admin")
password_input.send_keys("admin123")
login_button.click()

# Wait for login to process
time.sleep(3)

# Assert login success by checking for the presence of a dashboard element
# For example, check if the "Dashboard" header or menu is present
assert driver.find_element(By.ID, "welcome") is not None, "Login failed: Welcome message not found."

# Close the browser
driver.quit()