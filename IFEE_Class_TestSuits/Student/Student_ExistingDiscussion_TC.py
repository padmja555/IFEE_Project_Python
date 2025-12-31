from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time
import unittest

from Utils.CommonDriver import CommonDriver


class ExistingDiscussionTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Student"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"
    DESCRIPTION = "Responding to one of the discussion"
    DESCRIPTION1 = "A.srs describes what client is expecting from the system. For example in case of Gmail" \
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

    def expandPython_clickExistingDiscussionon(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(5)

        # Click on the discussion page
        self.chromedriver.find_element(By.XPATH, "//*[@id='cdk-accordion-child-0']/div/div[3]/a/div").click()
        time.sleep(5)

        self.chromedriver.find_element(By.ID, "mat-input-2").send_keys(Keys.SPACE)
        self.chromedriver.find_element(By.ID, "mat-input-2").send_keys(Keys.BACKSPACE)
        optionList = self.chromedriver.find_elements(By.XPATH, "//span[@class='mat-option-text']")
        count = 0
        for option in optionList:
            print("optiontext:" + option.text)
            option.click()
            break

    def createReplyLink(self, desc):
        # self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-3']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-3']").send_keys(desc)
        self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-3']").click()

        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-discussion/mat-card/mat-card-content/div/div[2]/div/mat-card[2]/div/form/div[2]/div/button[2] ").click()

    def check_ReplyExistsInList(self, desc):
        pagelist = self.chromedriver.find_elements(By.XPATH, "//div[@class='mat-line body-text']")
        isReplyFound = False
        for ele in pagelist:
            print('Total discussion: ', ele.text)
            if (ele.text == desc):
                isReplyFound = True;
                break

    def test_ExistingReply(self):
        self.loginApp()
        self.expandPython_clickExistingDiscussionon()
        self.createReplyLink(self.DESCRIPTION)
        isReplyFound = self.check_ReplyExistsInList(self.DESCRIPTION1)
        if (isReplyFound):
            print('This is discussion page reply button passed')
            self.assertTrue("New discussion test case passed", True)
        else:
            print("discussion reply test case failed")
            self.assertFalse("New discussion Description more than 2500 character. Please created defect in JIRA", False)

    def test_ExistingDiscussion_TitleMoreThan2500Chars(self):
        self.loginApp()
        self.expandPython_clickExistingDiscussionon()
        self.createReplyLink(self.DESCRIPTION1)
        isReplyFound = self.check_ReplyExistsInList(self.DESCRIPTION1)
        if (isReplyFound):
            print('This is discussion page reply button passed')
            self.assertTrue("New discussion test case passed", True)
        else:
            print("discussion reply test case failed")
            self.assertFalse("New discussion Description more than 2500 character. Please created defect in JIRA",
                             False)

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
            print("Test Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
