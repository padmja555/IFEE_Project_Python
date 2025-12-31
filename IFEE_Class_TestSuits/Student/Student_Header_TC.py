#**********************************************************************
#*  Company Name : Srasys Inc
#*  Project Name : IFEE web Application
#*
#*  Module/File Name : Student/Student_Header_TC.py
#*  Description      : Student Module, Studen Top Header scenario's
#*
#*  Author           : Padma Pamidi
#*  Creation Date    : Sept 02 2022
#*
#*  Change Log       :  Defect#   Author        Change Date      Description
#*                      ######    Padma Pamidi  Oct 5th 2022  included Profile Link scenario
#*                      JIRA-315  Padma         Oct 5th 2022   added Bell, Notification, and Logout
#*
#* copyright(C) Srasys Inc. All rights reserved
#************************************************************************

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as EC, wait
import unittest
from selenium.webdriver.support.wait import WebDriverWait
from Utils.CommonDriver import CommonDriver


class StudentHeader(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Student"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def LoginApp(self):
        self.chromedriver.get(self.APPURL)
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()


    def test_ActionLink(self):
        self.LoginApp()
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='Action']").click()
        actionPageObj=self.chromedriver.find_element(By.XPATH, "//mat-card-title[@class='mat-card-title']")
        print("text:", actionPageObj.text)

        if (actionPageObj.text == "Login into IFEE"):
            print("Login into IFEEE")
            self.assertFalse("Login into IFEE Profile link is not working. Please create defect in JIRA.", False)
        else:
            print("Login into IFEE Failed ")
            self.assertTrue("IFEE HomePage link is not working", True)

    def test_ProfileLink(self):
        self.LoginApp()
        time.sleep(2)
        # Click on profile-avatar/Expand
        self.chromedriver.find_element(By.XPATH,
                                        "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='Profile']").click()
        profilePageObj=self.chromedriver.find_element(By.XPATH, "//mat-card-title[@class='mat-card-title']")
        print("text:", profilePageObj.text)
        if (profilePageObj.text == "Login into IFEE"):
            print("Login into IFEEE")
            self.assertFalse("Login into IFEE Profile link is not working. Please create defect in JIRA.", False)
        else:
            print("Login into IFEE Failed ")
            self.assertTrue("Login into IFEE Profile link is not working", True)


    def test_IFEELogoutLink(self):
        self.LoginApp()
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()
        self.chromedriver.find_element(By.XPATH, "//button[@class='mat-focus-indicator mat-menu-item ng-star-inserted cdk-focused cdk-mouse-focused']").click()

        actionPageObj=self.chromedriver.find_element(By.XPATH, "//mat-card-title[@class='mat-card-title']")
        print("text:", actionPageObj.text)

        if (actionPageObj.text == "Login into IFEE"):
            print("Login into IFEEE")
            self.assertTrue("Lout  link is  working.", True)
        else:
            print("Login into IFEE Failed ")
            self.assertFalse("Login into IFEE Profile link is not working. Please create defect in JIRA.", False)



    def test_ActionLink(self):

        self.chromedriver.get("https://ifee-prod.web.app/login")
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertFalse(result.text, 'Login into IFEE')

    def test_NotificationLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        self.chromedriver.find_element(By.XPATH,
                                                 "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[2]").click()
        NotifyEle = self.chromedriver.find_element(By.XPATH,
                                              "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-dashboard/mat-card/mat-card-header/div/mat-card-title/h1")
        print("innerHTMl:", NotifyEle.get_attribute("innerHTML"))
        print("text:", NotifyEle.text)

        if (NotifyEle.text == "Welcome to IFEE"):
            print("Welcome to  IFEE")
            self.assertFalse("IFEE Notification link is not working . please create defect in JIRA", False)
        else:
            print("Welcome to IFEE Passed ")
            self.assertFalse("IFEE Notification link is working", True)

    def test_EyeLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)

        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertFalse(result.text, 'Login into IFEE')


    def tearDown(self):
        if (self._testMethodName != "test_EyeLink"):
            screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
            print(screenShotName + ",Name:" + self._testMethodName)
            self.chromedriver.get_screenshot_as_file(screenShotName)
            print("Test Completed")

    @classmethod
    def tearDownClass(self):
        self.chromedriver.close()
        self.chromedriver.quit()
        print("Test Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)

