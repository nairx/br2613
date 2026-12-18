from selenium import webdriver
from selenium.webdriver.common.by import By 
driver = webdriver.Chrome()
# driver.get("http://127.0.0.1:5500/index2.html")
driver.get("https://www.broadridge.com/")
heading = driver.find_element(By.TAG_NAME,"h1")
print(heading.text)
paragraphs = driver.find_elements(By.TAG_NAME,"p")
for paragraph in paragraphs:
    print(paragraph.text)
driver.quit()