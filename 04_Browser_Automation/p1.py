from selenium import webdriver 
driver = webdriver.Chrome()
driver.get("https://www.broadridge.com")
print(driver.title)
driver.quit()