from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest

INVALID_PWD = "Welcome@20221234"
SPECIALCHAR_UID = "fdjlffg@#$%78"
SPECIALCHAR_PWD = "@#$%^&*()@20221234"
CHROMEPATH = "C:/Driver1/chromedriver_win32/chromedriver.exe"

chromedriver = webdriver.Chrome(CHROMEPATH)
chromedriver.implicitly_wait(10)
chromedriver.maximize_window()

chromedriver.get("https://ifee-prod.web.app/login")
chromedriver.find_element(By.ID, "mat-input-0").send_keys(SPECIALCHAR_UID)

# Padma- TODO-CheckLogin Button is Enable or not and Proceed To Click
chromedriver.find_element(By.ID, "mat-input-1").send_keys(SPECIALCHAR_PWD)
loginButtonEle=chromedriver.find_element(By.XPATH, "/html/body/app-root/app-login/div/mat-card/mat-card-content/form/button")
# if (loginButtonEle.is_enabled()):
chromedriver.find_element(By.XPATH, "/html/body/app-root/app-login/div/mat-card/mat-card-content/form/button").click()
print("printing the current url:", chromedriver.current_url)
time.sleep(2)
result = chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
print("Result Value:" + result.text)


