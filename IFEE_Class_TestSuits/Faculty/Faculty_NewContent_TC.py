import time
import unittest
# from datetime import datetime
import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.common.exceptions import TimeoutException
from Utils.CommonDriver import CommonDriver


class NewContentTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Faculty"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"

    TITLE1 = "Python Assignment "
    DESCRIPTION1 = "Python Assignment decscription details"
    TITLE2 = "Python Assignment 123456789-I, Python Assignment 123456789-II, Python Assignment 123456789-III" \
             " , Python Assignment 123456789-IV, Python Assignment 123456789-V, Python Assignment 123456789-VI" \
             ", Python Assignment 123456789-VII, Python Assignment 123456789-VIII, Python Assignment 123456789-IX, Python Assignment 123456789-X" \
             ", Python Assignment 123456789-XI "
    DESCRIPTION2 = "Python Assignment decscription details"
    TITLE3 = "Python Assignment-Testing Description > 2,500 characters "
    DESCRIPTION3 = "A.srs describes what client is expecting from the system. For example in case of Gmail" \
                   "SRS consists details like first page should be login, to access mail box user should be authenticated." \
                   "FRS describes how above requirements will be developed .in FRS, the functionality in SRS will be written down in more technical terms" \
                   "For example in case of Gmail FRS consists details like for login whatfields should be present and what are valid inputs. This means FRS will" \
                   "have screen level details of the applicationA.srs describes what client is expecting from the system." \
                   "For example in case of Gmail SRS consists details like first page " \
                   "should be login, to access mail box user should be authenticated." \
                   "FRS describes how above requirements will be developed .in FRS, the " \
                   "functionality in SRS will be written down in more technical terms." \
                   "For example in case of Gmail FRS consists details like for login what " \
                   "fields should be present and what are valid inputs. This means FRS will" \
                   "have screen level details of the applicationA.srs describes what client" \
                   "is expecting from the system. For example in case of Gmail SRS consists " \
                   "details like first page should be login, to access mail box user should" \
                   "be authenticated. FRS describes how above requirements will be developed .in FRS, the functionality in SRS will be written " \
                   "down in more technical terms. For example in case of Gmail FRS consists details like for login what fields should be " \
                   "present and what are valid inputs. This means FRS will have screen level details of the application" \
                   "A.srs describes what client is expecting from the system." \
                   "For example in case of Gmail SRS consists details like first page" \
                   "should be login, to access mail box user should be authenticated." \
                   "FRS describes how above requirements will be developed .in FRS, the" \
                   "functionality in SRS will be written down in more technical terms." \
                   "For example in case of Gmail FRS consists details like for login what" \
                   "fields should be present and what are valid inputs. This means FRS will" \
                   "have screen level details of the applicationA.srs describes what clien" \
                   "is expecting from the system. For example in case of Gmail SRS consists" \
                   "details like first page should be login, to access mail box user should" \
                   " be authenticated. FRS describes how above requirements will be developed" \
                   "in FRS, the functionality in SRS will be written down in more technical" \
                   "terms. For example in case of Gmail FRS consists details like for login" \
                   "what fields should be present and what are valid inputs. This means FRS in the" \
                   "will have screen level details of the applicationAA.srs describes what client" \
                   "For example in case of Gmail SRS consists details  what client is expecting from the system like first page " \
                   "what means that should be login, to access mail box user should be authenticated."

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

    def expandPython_clickNewContent(self):
        time.sleep(4)
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(20)

        # Click on the content page
        self.chromedriver.find_element(By.XPATH,
                                       "//a[@class='mat-list-item mat-focus-indicator ng-tns-c156-10 menu-list-item expanded']//div[@class='mat-list-item-content'][normalize-space()='Content']").click()
        time.sleep(15)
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

    def test_NewContent(self):
        self.loginApp()
        publishDate = (datetime.datetime.now() + datetime.timedelta(days=15)).strftime("%m/%d/%Y")

        self.expandPython_clickNewContent()
        self.createNewContent(self.TITLE1, self.DESCRIPTION1, publishDate)
        time.sleep(2)
        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(10);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)


        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if h2Ele != "Your Content has been published":
            print("New content test case PASSED")
            self.assertFalse("NewContent test case. Please create defect in JIRA", False)
        elif h2Ele == "Your Content has been published":
            print("New content test case failed")
            self.assertTrue('New content test passed', True)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()
        # time.sleep(2)

    def test_NewContent_TitleMoreThan150Chars(self):
        self.loginApp()
        self.expandPython_clickNewContent()
        # time.sleep(14)
        Publishdate = (datetime.datetime.now() + datetime.timedelta(days=7)).strftime("%m/%d/%Y")
        self.createNewContent(self.TITLE2, self.DESCRIPTION2, Publishdate)
        time.sleep(3)

        h2Ele1 = self.chromedriver.find_element(By.XPATH,
                                                "//*[@id='mat-dialog-title-0']")  # the element you want to scroll to
        time.sleep(10)
        ActionChains(self.chromedriver).move_to_element(h2Ele1).perform()
        h1element = h2Ele1.get_attribute("innerHTML")

        #h1element = self.chromedriver.find_element(By.ID, "mat-dialog-title-0").get_attribute("innerHTML")
        print("contentelemet:" + h1element)
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if h1element != "Your Content has been published":
            print("New content test case failed")
            print("New content test case PASSED")
            self.assertTrue("NewContent Title more than 150 characters. Please create defect in JIRA", True)
        elif h1element == "Your Content has been published":
            self.assertFalse('New content test passed', False)
    def test_NewContent_DescriptionMoreThan2500Chars(self):
        self.loginApp()
        Publishdate = (datetime.datetime.now() + datetime.timedelta(days=7)).strftime("%m/%d/%Y")
        time.sleep(3)
        self.expandPython_clickNewContent()
        self.createNewContent(self.TITLE3, self.DESCRIPTION3, Publishdate)
        time.sleep(3)
        h2Ele1 = self.chromedriver.find_element(By.XPATH,
                                                "//*[@id='mat-dialog-title-0']")  # the element you want to scroll to
        time.sleep(10)
        ActionChains(self.chromedriver).move_to_element(h2Ele1).perform()
        h1element = h2Ele1.get_attribute("innerHTML")

        # h1element = self.chromedriver.find_element(By.ID, "mat-dialog-title-0").get_attribute("innerHTML")
        print("contentelemet:" + h1element)
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if h1element != "Your Content has been published":
            print("New content test case failed ")
            self.assertTrue("New content Description more than 2500 character. Please created defect in JIRA", True)
        elif h1element == "Your Content has been published":
            print("New content test case passed")
            self.assertFalse("New content test case passed", False)

    def test_NewContent_Previousdate(self):
        self.loginApp()
        Publishdate = (datetime.datetime.now() + datetime.timedelta(days=-10)).strftime("%m/%d/%Y")
        # time.sleep(10)
        self.expandPython_clickNewContent()

        if (self.createNewContent(self.TITLE1, self.DESCRIPTION1, Publishdate) == False):

            self.assertTrue("New content is working as expected ", True)
        else:
            self.assertFalse("New content not working as expected ", False)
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
