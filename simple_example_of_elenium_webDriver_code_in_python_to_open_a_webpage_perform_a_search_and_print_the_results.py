from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Set up the WebDriver (make sure you have the appropriate driver installed)
driver = webdriver.Chrome()  # or webdriver.Firefox() for Firefox

try:
    # Open a website
    driver.get("https://www.google.com")
    
    # Find the search box element
    search_box = driver.find_element(By.NAME, "q")
    
    # Enter a search query
    search_box.send_keys("DeepAI")
    
    # Submit the search
    search_box.send_keys(Keys.RETURN)
    
    # Wait for the results to load
    driver.implicitly_wait(5)
    
    # Print the titles of the search results
    results = driver.find_elements(By.CSS_SELECTOR, 'h3')
    for index, result in enumerate(results[:5], start=1):
        print(f"{index}. {result.text}")
        
finally:
    # Close the browser
    driver.quit()