import datetime
import itertools
import unittest
import time

import ddt
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data
from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.common.exceptions import TimeoutException
from Utils.CommonDriver import CommonDriver


@ddt
class NewContentTest_DDT(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    count = 0
    id_iter = itertools.count()  # sequence counter (usually used for IDs)

    # skiptest=0
    """
    UID = "Faculty"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"

    title="java script"
    desc = "Java script is script language"
    """
    UPLOADFILE = "C:\\Downloadfile\\newfile.txt"

    @classmethod
    def setUpClass(self):
        print("setup")
        self.chromedriver = CommonDriver().getDriver()
        # result = CommonDriver().read_data_from_excel(self.XLS_FILENAME, self.SHEET_NAME)
        # print("results:", result)

    def setUp(self):
        # self.count=next(self.id_iter)

        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def loginApp(self, APPURL, UID, PWD):
        self.chromedriver.get(APPURL)
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)

        if (result.text == "Welcome to IFEE"):
            print("\n Inside if:" + result.text)
            return True
        else:
            return False

    def expandPython_clickNewContent(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(5)

        # Click on the content page
        self.chromedriver.find_element(By.XPATH,
                                       "//a[@class='mat-list-item mat-focus-indicator ng-tns-c156-10 menu-list-item expanded']//div[@class='mat-list-item-content'][normalize-space()='Content']").click()
        time.sleep(10)
        # Click on New content
        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='New Content']").click()

    def createNewContent(self, title, desc, publishDate):
        # Enter text in the content
        self.chromedriver.find_element(By.CSS_SELECTOR, "#mat-input-3").send_keys("javascript")
        self.chromedriver.find_element(By.CSS_SELECTOR, "textarea[placeholder='start typing here.....']").send_keys(
            "Javascript is content")
        # set publish date directly ----#appoarch 1
        self.chromedriver.find_element(By.ID, 'mat-input-4').send_keys(publishDate)
        pubObj = self.chromedriver.find_element(By.CSS_SELECTOR,
                                                ".mat-focus-indicator.publish-content-btn.mat-raised-button.mat-button-base")
        if (pubObj.is_enabled()):
            print("publish is date is enabled ")
            # Click on the date of publish
            self.chromedriver.find_element(By.CSS_SELECTOR,
                                           ".mat-focus-indicator.publish-content-btn.mat-raised-button.mat-button-base").click()
            return True
        else:
            print("publish date is disabled")
            return False

    @data(*CommonDriver().read_data_from_excel("C:\\SeleniumPractice\\IFEE_Data_Sheet.xlsx", "NewContentCreation"))
    @unpack
    def test_NewContent(self, APPURL, UID, PWD, TITLE, DESC,ExpectedResult):
        self._testMethodName = "test_NewContent_" + str(next(self.id_iter))
        print("testmethod :" + self._testMethodName)
        print("title length:", len(str(TITLE)))
        print("description lengt:", len(str(DESC)))
        loginRetVal = self.loginApp(APPURL, UID, PWD)
        publishDate = (datetime.datetime.now() + datetime.timedelta(days=15)).strftime("%m/%d/%Y")
        if (loginRetVal == True):
            self.expandPython_clickNewContent()
            self.createNewContent(TITLE, DESC, publishDate)
            time.sleep(2)
            h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
            self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
            time.sleep(10);
            h2Ele = h2Ele1.get_attribute("innerHTML")
            print("h2Ele111:" + h2Ele)
            self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

            if (h2Ele == "Your Content has been published"
                    and len(TITLE) <= 150 and len(DESC) <= 2500):
                print("New content test case PASSED")
                self.assertTrue("New content test case PASSED", True)
            else:
                print('create assignment test failed ')
                error = "Test case is failed. As it did not meet requirments."
                if (len(TITLE) > 150):
                    error = error + "Title is more than 150 characters."
                elif (len(DESC) > 2500):
                    error = error + "Description is more than 2500 characters."
                    error = error + "<br> New Content is created pass Please create a defect in JIRA"
                self.assertFalse(error, False)
        else:  # Login failure error
            self.assertFalse("login failed invaild userid or password ", False)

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
