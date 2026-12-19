from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://automationexercise.com")
print("Title:", driver.title)
assert "Automation Exercise" in driver.title
driver.quit()