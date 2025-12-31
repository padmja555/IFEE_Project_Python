from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest

from Utils.CommonDriver import CommonDriver


class ListOfAssignment(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Faculty"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"
    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def loginApp(self):
        self.chromedriver.get(self.APPURL)
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)

    def expandPython_clickAssignment(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(5)
        # Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                                       "(//div[@class='mat-list-item-content'][normalize-space()='Assignments'])[1]").click()

    def test_OpenClosed_Assignment(self):
        self.loginApp()
        self.expandPython_clickAssignment()
        time.sleep(3)
        # click on Open tab
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-tab-label-0-0']").click()

        OpenAssignmentListBox = self.chromedriver.find_element(By.XPATH,
                                                               "//*[@id='mat-tab-content-0-0']/div/mat-selection-list")

        items = OpenAssignmentListBox.find_elements(By.TAG_NAME, 'mat-list-option')
        print('Total Open Assignments: ', len(items))

        # Click on the Close Link
        time.sleep(3)
        # click on Close tab
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-tab-label-0-1']").click()

        OpenAssignmentListBox = self.chromedriver.find_element(By.XPATH,
                                                               "//*[@id='mat-tab-content-0-1']/div/mat-selection-list")
        items = OpenAssignmentListBox.find_elements(By.TAG_NAME, 'mat-list-option')
        print('Total Closed Assignments: ', len(items))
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
