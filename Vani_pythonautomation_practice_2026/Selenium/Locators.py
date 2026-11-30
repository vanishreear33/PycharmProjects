# 1. ID
# from selenium import webdriver
# import time
# from selenium.webdriver.common.by import By
# driver=webdriver.Chrome()
# driver.get("https://www.saucedemo.com/")
# time.sleep(5)
# print(driver.title)
# Actual_title=driver.title
# expect_title="Swag Labs"
# assert Actual_title == expect_title
#
#
# time.sleep(5)
# username=driver.find_element(By.ID,'user-name')
# password =driver.find_element(By.ID,'password')
# login=driver.find_element(By.ID,'login-button')
#
#
# username.clear()
# time.sleep(5)
# username.send_keys("standard_user")
#
#
# password.clear()
# time.sleep(5)
# password.send_keys("secret_sauce")
#
#
# time.sleep(5)
# login.click()
# time.sleep(5)
#
#
# driver.close()

# # 2. NAME
# from selenium import webdriver
# import time
# from selenium.webdriver.common.by import By
# driver=webdriver.Chrome()
# driver.get("https://www.saucedemo.com/")
# time.sleep(5)
# print(driver.title)
# Actual_title=driver.title
# expect_title="Swag Labs"
# assert Actual_title == expect_title
#
# time.sleep(5)
# username=driver.find_element(By.NAME,'user-name')
# password =driver.find_element(By.NAME,'password')
# login=driver.find_element(By.NAME,'login-button')
#
# username.clear()
# time.sleep(5)
# username.send_keys("standard_user")
#
# password.clear()
# time.sleep(5)
# password.send_keys("secret_sauce")
#
# time.sleep(5)
# login.click()
# time.sleep(5)
#
# driver.close()

from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("C:\\Users\\dell\\PycharmProjects\\BG_2026_Work\\QC28_Batch\\Selenium\\QC28_Locator_Practice.html")


#ID
# time.sleep(5)
# driver.find_element(By.ID,"user-input").send_keys("Hello Good Evening")
# time.sleep(5)
#Name
# driver.find_element(By.NAME,"password").send_keys("123456")
# time.sleep(5)
#
# driver.find_element(By.NAME,"submit-login").click()
time.sleep(5)


#Class
x=driver.find_element(By.CLASS_NAME,"test-paragraph.highlighted").text
print(x)


#Using tag name
l=driver.find_elements(By.TAG_NAME,'a')
for i in l:
   if i.text=="BG":
       print(i.text)
driver.close()

