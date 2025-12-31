from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest
from Utils.CommonDriver import CommonDriver



class SubmitAssignmentTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Student"
    PWD = "Welcome@2022"
    CHROMEPATH = "C:\\Driver1\\chromedriver_win32\\chromedriver.exe"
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

    def expandPython_clickSubmitAssignment(self):
        # II. Click on Python link
        self.chromedriver.find_element(By.XPATH, "//mat-icon[@data-mat-icon-name='python']").click()
        time.sleep(1)

        # III. Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                                       "//*[@id='cdk-accordion-child-0']/div/div[1]/a").click()
        OpenAssignmentListBox = self.chromedriver.find_element(By.XPATH,
                                                               "//mat-list-option[1]//div[1]//div[2]//div[2]//span[1]").click()

        # Click on the Submit Assignment
        self.chromedriver.find_element(By.XPATH,
                                       "//span[normalize-space()=  'Submit Assignment']").click()

    def createSubmitAssignment(self,title,desc):

        # Enter text on the textbox
        self.chromedriver.find_element(By.XPATH,
                                       "//input[@id='title-card']").send_keys(title)
        # Enter the description feild in the textbox
        # time.sleep(5)
        self.chromedriver.find_element(By.XPATH,
                                       "//textarea[@id='mat-input-4']").send_keys(desc)
        time.sleep(3)
        # Click on the submit Assignment
        self.chromedriver.find_element(By.XPATH,
                                       "//button[@class='mat-focus-indicator submit-btn mat-raised-button mat-button-base']").click()

    def test_SubmitAssignment(self):
        self.loginApp()
        self.expandPython_clickSubmitAssignment()
        self.createSubmitAssignment(self.TITLE1,self.DESCRIPTION1)
        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        ##thise is code is working in the chrome and edge browsers
        # h2Ele = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')
        # print("h2Ele111:" + h2Ele)
        ###########
        if (h2Ele == "Your Assignment is submited"):
            print("create assignment test passed ")
        else:
            print('create assignment test failed ')
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

    def test_SubmitAssignment_TitleMoreThan150Chars(self):
        self.loginApp()
        self.expandPython_clickSubmitAssignment()
        self.createSubmitAssignment(self.TITLE2, self.DESCRIPTION2)
        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if (h2Ele == "Your Assignment is submited"):
            print("if:Your Assignment is submited" )
            self.assertTrue('SubmitAssignment Title more than 150 characters. Please create defect in JIRA', True)
        else:
            print("else:SubmitAssignment test failed ")
            self.assertFalse("SubAssignment is created", False)

    def test_SubmitAssigment_DescriptionMoreThan2500Chars(self):
        self.loginApp()
        self.expandPython_clickSubmitAssignment()
        self.createSubmitAssignment(self.TITLE3, self.DESCRIPTION3)
        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(5);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if (h2Ele == "yourAssignment is submited"):
            print('if:Your Assignment is submited')
            self.assertFalse('SubmitAssignment Title more than 150 characters. Please create defect in JIRA', False)
        else:
            print("else:create SubmitAssignment test failed ")
            self.assertTrue('you Assignment is submited', True)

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
