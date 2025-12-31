import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from Utils.CommonDriver import CommonDriver

class FacultyOnlineAssignment(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Faculty"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        def setUp(self):
            # self.chromedriver=CommonDriver().getDriver()
            print("I am set up")
    def LoginApp(self):
        self.chromedriver.get(self.APPURL)
        #chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()


    def expandPython_clickNewAssign(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                   "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(5)
        # Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                                   "(//div[@class='mat-list-item-content'][normalize-space()='Assignments'])[1]").click()

        # click on the New Assignment
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='New Assignment']").click()


    def test_OnlineAssignment(self):
        self.LoginApp()
        self.expandPython_clickNewAssign()
        # Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                             "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-assignments/mat-card/mat-card-content/div/div[2]/div/app-create-new-assignment/mat-card/mat-card-content/div/mat-card[2]/mat-card-content").click()
        newAssHeaderObj =self.chromedriver.find_element(By.XPATH,
                             "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-assignments/mat-card/mat-card-content/div/div[2]/div/app-create-new-assignment/mat-card/mat-card-header/div/mat-card-title")
        print("NewAssignment:", newAssHeaderObj.text)
        if newAssHeaderObj.text != "Create new assignment":
            print("Create new assignment Failed ")
            self.assertTrue("Online Assignment link is not working",True)
        else:
            self.assertFalse("Online Assignment link is not working. Please create defect in JIRA.", False)

    def tearDown(self):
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
