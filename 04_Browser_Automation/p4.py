from selenium import webdriver
from selenium.webdriver.common.by import By 
from time import sleep
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5500/index.html")
sleep(2)
email = driver.find_element(By.NAME,"email")
email.send_keys("admin")
sleep(2)
password = driver.find_element(By.NAME,"password")
password.send_keys("12834")
sleep(2)
submit = driver.find_element(By.ID,"idSubmit")
submit.click()
sleep(2)
message = driver.find_element(By.ID,"idMessage")
print(message.text)
driver.quit()