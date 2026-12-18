from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.wipro.com/")
driver.save_screenshot("website.png")
driver.quit()