from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest
from Utils.CommonDriver import CommonDriver

class FacultySideNavBarTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Faculty"
    PWD = "Welcome@2022"
    # CHROMEPATH = "C:\\Driver1\\chromedriver_win32\\chromedriver.exe"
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
    def getBannerEle(self):
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[3]/div/a/div").click()
        bannerObj = self.chromedriver.find_element(By.XPATH,
                                                   "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-dashboard/mat-card/mat-card-header/div/mat-card-title/h1")
        print("bannerObj.innrHTML:", bannerObj.get_attribute("innerHTML"))
        return bannerObj

    def test_HomePageLink(self):
        self.LoginApp()
        homePageObj = self.getBannerEle()
        print("innerHTML:", homePageObj.get_attribute("innerHTML"))
        print("text:", homePageObj.text)
        if (homePageObj.text == "Welcome to IFEE"):
            print("Welcome to IFEE")
            self.assertTrue("IFEE Home link is  working.", True)
        else:
            print("Welcome to IFEE Failed ")
            self.assertFalse("IFEE HomePage link is not working", False)

    def test_SettingsLink(self):
        self.LoginApp()
        settingObj = self.getBannerEle()
        print("innerHTML:", settingObj.get_attribute("innerHTML"))
        print("text:", settingObj.text)
        if (settingObj.text == "Welcome to IFEE"):
            print("Welcome to IFEE")
            self.assertFalse("IFEE Setting link is not working. Please create defect in JIRA ", False)
        else:
            print("Welcome to IFEE Failed ")
            self.assertTrue("IFEE Settings link is working", True)
        time.sleep(2)

    def test_InstituteLink(self):
        self.LoginApp()
        instituteObj = self.getBannerEle()
        print("instituteObj.innrHTML:", instituteObj.get_attribute("innerHTML"))
        print("text:", instituteObj.text)
        if (instituteObj.text == "Welcome to IFEE"):
            print("Welcome to IFEE")
            self.assertFalse("IFEE Institute link is not working. Please create defect in JIRA ", False)
        else:
            print("Welcome to IFEE Failed ")
            self.assertTrue("IFEE Institute link is working", True)

    def test_sessionEnableLink(self):
        self.LoginApp()
        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='Enrolled']").click()
        sessionEnableObj = self.getBannerEle()
        # enabObj=self.getBannerEle()
        print("innerHTML:", sessionEnableObj.get_attribute("innerHTML"))
        print("text:", sessionEnableObj.text)
        if (sessionEnableObj.text == "Welcome to IFEE"):
            print("Welcome to IFEE")
            self.assertTrue("IFEE Session Enable link is  working.", True)
        else:
            print("Welcome to IFEE Failed ")
            self.assertFalse("IFEE Seesion Enable link is not working", False)

    def test_PythonLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()

        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(1)
        # Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                                       "//*[@id='cdk-accordion-child-0']/div/div[1]/a").click()

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)

    @classmethod
    def tearDownClass(self):
        self.chromedriver.close()
        self.chromedriver.quit()
        print("Test Completed")
        print("Test Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)


