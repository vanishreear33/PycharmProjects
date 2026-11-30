import time
from selenium import webdriver
#
# driver=webdriver.Chrome()
# driver.get("https://www.purplle.com/")
# time.sleep(1)

# 1.Chrome
driver=webdriver.Chrome()
driver.get("https://tech-training-qacircle.github.io/locator-practice/src/locatorPractice.html")
time.sleep(5)
print(driver.title)
Actual_title=driver.title
expect_title="Automation Practice"
if Actual_title==expect_title:
    print("Test Pass : Chrome Browser Successfully Launched")
else:
    print("Test Failed")
driver.close()

#2.Firefox
driver=webdriver.Firefox()
driver.get("https://tech-training-qacircle.github.io/locator-practice/src/locatorPractice.html")
time.sleep(5)
print(driver.title)
Actual_title=driver.title
expect_title="Automation Practice"
if Actual_title==expect_title:
    print("Test Pass : Firefox Browser Successfully Launched")
else:
    print("Test Failed")
driver.close()

#3.Edge
driver=webdriver.Edge()
driver.get("https://tech-training-qacircle.github.io/locator-practice/src/locatorPractice.html")
time.sleep(5)
print(driver.title)
Actual_title=driver.title
expect_title="Automation Practice"
if Actual_title==expect_title:
    print("Test Pass : Edge Browser Successfully Launched")
else:
    print("Test Failed")
driver.close()