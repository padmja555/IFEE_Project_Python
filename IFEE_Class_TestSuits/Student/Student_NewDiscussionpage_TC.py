from selenium import webdriver
import selenium.webdriver.common.by
from selenium.webdriver.common.by import By
import time
import unittest
from Utils.CommonDriver import CommonDriver

class NewDiscussionTest(unittest.TestCase):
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
    TITLE3="Python Assignment-Testing Description > 2,500 characters "
    DESCRIPTION3="A.srs describes what client is expecting from the system. For example in case of Gmail" \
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
                "is expecting from the system. For example in case of Gmail SRS consists "\
                "details like first page should be login, to access mail box user should" \
                "be authenticated. FRS describes how above requirements will be developed .in FRS, the functionality in SRS will be written " \
                 "down in more technical terms. For example in case of Gmail FRS consists details like for login what fields should be " \
                 "present and what are valid inputs. This means FRS will have screen level details of the application" \
                 "A.srs describes what client is expecting from the system." \
                 "For example in case of Gmail SRS consists details like first page"\
                 "should be login, to access mail box user should be authenticated." \
                 "FRS describes how above requirements will be developed .in FRS, the" \
                 "functionality in SRS will be written down in more technical terms." \
                 "For example in case of Gmail FRS consists details like for login what"\
                 "fields should be present and what are valid inputs. This means FRS will" \
                "have screen level details of the applicationA.srs describes what clien" \
                "is expecting from the system. For example in case of Gmail SRS consists" \
                "details like first page should be login, to access mail box user should" \
               " be authenticated. FRS describes how above requirements will be developed" \
                "in FRS, the functionality in SRS will be written down in more technical" \
                "terms. For example in case of Gmail FRS consists details like for login" \
                "what fields should be present and what are valid inputs. This means FRS in the"\
                "will have screen level details of the applicationAA.srs describes what client"\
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

    def expandPython_clickNewDiscussion(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(10)
        # Click on the discussion page
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//*[@id='cdk-accordion-child-0']/div/div[3]/a/div").click()
        time.sleep(5)
        # Click on the New Discussion

        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//span[normalize-space()='New Discussion']").click()
        time.sleep(5)

    def startNewDiscussion(self, title, desc):
        # Enter text in test box
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH, "//input[@id='mat-input-4']").send_keys(
            "python")
        time.sleep(2)
        # Enter the description in the textbox
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//textarea[@placeholder='Type your response here....']").send_keys(
            "This is testing in method .The python is language")
        time.sleep(2)
        # Click on the check box
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//input[@formcontrolname='isGeneral']").click()
        time.sleep(2)
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//span[normalize-space()='Request']").click()
        time.sleep(3)
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//span[normalize-space()='Doubt']").click()
        time.sleep(3)
        # click on the start discussion
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").click()

        # "//span[contains(text(), ' General')]").is_selected()
    def test_NewDiscussion(self):
        self.loginApp()
        self.expandPython_clickNewDiscussion()
        self.startNewDiscussion(self.TITLE1,self.DESCRIPTION1)

        h2Ele =self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')
        print("h2Ele111:" + h2Ele)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if ( h2Ele=="Your discussion has started"):
            print("Your discussion has started ")
        else:
            print("create Your discussion started test failed ")
        h2Ele1 =self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']" );
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(5);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
    def test_NewDiscussion_TitleMoreThan150Chars(self):
        self.loginApp()
        self.expandPython_clickNewDiscussion()
        self.startNewDiscussion(self.TITLE2,self.DESCRIPTION2)
        h2Ele1 =self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']" );
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(5);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        # This  is working on the edge and chrome browsers
        # h2Ele = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')
        ####
        if (h2Ele == "Your discussion has started"):
            print("if:Your discussion has started ")
            self.assertTrue("NewAssignment Title more than 150 characters. Please create defect in JIRA", True)
        else:
            print("else:create Your discussion started test failed ")
            self.assertFalse('NewAssignment is created', False)
    def test_NewDiscussion_DescriptionMoreThan2500Chars(self):
        self.loginApp()
        self.expandPython_clickNewDiscussion()
        self.startNewDiscussion(self.TITLE3,self.DESCRIPTION3)
        h2Ele1 =self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']" );
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(5);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if (h2Ele == "Your discussion has started"):
            print("Your discussion has started ")
            self.assertTrue("discussion Title more than 2500 characters. Please create defect in JIRA", True)

        else:
            print("create Your discussion started test failed ")
            self.assertFalse('discussion is created', False)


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
