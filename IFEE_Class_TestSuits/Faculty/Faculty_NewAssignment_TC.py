import datetime
import unittest
import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By

from selenium.webdriver import Keys
from selenium.webdriver.common.devtools.v102 import browser
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.common.exceptions import TimeoutException
from Utils.CommonDriver import CommonDriver


class NewAssignmentTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    # skiptest=0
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

    def expandPython_clickSubmitAssign(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(15)
        # Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                                       "(//div[@class='mat-list-item-content'][normalize-space()='Assignments'])[1]").click()

        # click on the New Assignment
        time.sleep(15)
        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='New Assignment']").click()

        # Click on the Submission button
        self.chromedriver.find_element(By.XPATH,
                                       "//mat-card-content[normalize-space()='Submission Assignment']").click()

    def createAssignment(self, title, desc, duedate):
        # Click on Tittle of the Assignment
        self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-3']").send_keys(title)
        time.sleep(2)
        # Enter description of the textbox
        self.chromedriver.find_element(By.XPATH, "//textarea[@placeholder='Describe yourself here...']").send_keys(desc)
        # Select the re-eualation button
        self.chromedriver.find_element(By.XPATH, "//input[@type='checkbox']").click()

        # Upload the file
        remove_hidden_class = "document.evaluate('//app-file-upload/input', document, null, " \
                              "XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.classList.remove(" \
                              "'input-fileupload-hidden') "
        self.chromedriver.execute_script(remove_hidden_class)
        self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").send_keys("C:\\Downloadfile\\newfile.txt")

        # due date
        wait = WebDriverWait(self.chromedriver, 10)
        date = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='mat-input-4']")))
        # duedate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
        date.send_keys(duedate)
        print("set the date time and hours")
        for a in range(6):
            date.send_keys(Keys.ARROW_RIGHT)

        # Click on max score
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-assignments/mat-card/mat-card-content/div/div[2]/div/app-create-new-assignment/app-submission-assignment-form/form/mat-card/mat-card-content/div[4]/span[2]/mat-icon[1]").click()
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-assignments/mat-card/mat-card-content/div/div[2]/div/app-create-new-assignment/app-submission-assignment-form/form/mat-card/mat-card-content/div[4]/span[2]/mat-icon[1]").click()
        time.sleep(4)

        # Click on the Create assignment
        self.chromedriver.find_element(By.XPATH, "//span[contains(text(),'Create Assignment')]").click()
        # wait = WebDriverWait(chromedriver, 10)
        # WebDriverWait(chromedriver, 100).until(EC.alert_is_present())
        # myalertwindow=chromedriver.switch_to.alert
        # print(myalertwindow.text)
        # myalertwindow.accept()
        # element =chromedriver.find_element(By.ID,"mat-dialog-title-2").get_attribute("Your Assignment is created")
        # print(element)
        time.sleep(12)

    def test_NewAssignment(self):
        self.loginApp()
        # dueDate = (datetime.datetime.now() + datetime.timedelta(days=15)).strftime("%m%d%Y")
        dueDate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")

        self.expandPython_clickSubmitAssign()
        self.createAssignment(self.TITLE1, self.DESCRIPTION1, dueDate)
        time.sleep(5)

        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']")  # the element you want to scroll to
        ActionChains(self.chromedriver).move_to_element(h2Ele1).perform()
        h2Ele=h2Ele1.get_attribute("innerHTML")
        time.sleep(15)


        # Click close button on the new assignement created confirmation dialog
        # h2Ele =self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')

        print("h2Ele111:" + h2Ele)
        if (h2Ele == "Your Assignment is created"):
            print("create assignment test passed ")
        else:
            print('create assignment test failed ')
        # h2Element1 = self.chromedriver.find_element(By.XPATH, ("//*[@id='mat-dialog-title-0']")).get_attribute(
        #     "innerHTML")
        # print("element :" + h2Element1)
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

    # @unittest.skip(skiptest==1)
    def test_NewAssigment_TitleMoreThan150Chars(self):
        self.loginApp()
        self.expandPython_clickSubmitAssign()
        # dueDate = (datetime.datetime.now() + datetime.timedelta(days=7)).strftime("%m%d%Y")
        dueDate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
        self.createAssignment(self.TITLE2, self.DESCRIPTION2, dueDate)
        time.sleep(15)
        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(5);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        """"
        # Click close button on the new assignement created confirmation dialog
        h2Ele = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')
        print("h2Ele111:" + h2Ele)
        time.sleep(5)
        """
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if (h2Ele == "Your Assignment is created"):
            print("create assignment test passed ")
            self.assertFalse("NewAssignment Title more than 150 characters. Please create defect in JIRA", False)
        else:
            print("create assignment test failed ")
            self.assertTrue("NewAssignment is created", True)

    # @unittest.skip(skiptest==1)
    def test_NewAssigment_DescriptionMoreThan2500Chars(self):
        self.loginApp()
        self.expandPython_clickSubmitAssign()
        # dueDate = (datetime.datetime.now() + datetime.timedelta(days=9)).strftime("%m%d%Y")
        dueDate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
        self.createAssignment(self.TITLE3, self.DESCRIPTION3, dueDate)
        # Click close button on the new assignement created confirmation dialog
        time.sleep(20)

        h2Ele1 =self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']" );
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(5);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)

        # This  is working on the edge and chrome browsers
        # h2Ele = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')
        ####

        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if (h2Ele == "Your Assignment is created"):
            print("create assignment test passed ")
            self.assertFalse("NewAssignment Description more than 2,500 characters.Please create defect in JIRA", False)
        else:
            print("create assignment test pass ")
            self.assertTrue("NewAssignment is created", True)

    # @unittest.skip(skiptest==1)
    def test_NewAssigment_Previousdate(self):
        self.loginApp()
        self.expandPython_clickSubmitAssign()
        # dueDate = (datetime.datetime.now() + datetime.timedelta(days=-10)).strftime("%m%d%Y")
        dueDate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
        self.createAssignment(self.TITLE3, self.DESCRIPTION3, dueDate)
        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']");
        self.chromedriver.execute_script("arguments[0].scrollIntoView(true);", h2Ele1)
        time.sleep(10);
        h2Ele = h2Ele1.get_attribute("innerHTML")
        print("h2Ele111:" + h2Ele)
        time.sleep(5)
        """""
        h2Ele = WebDriverWait(self.chromedriver, 30).until(EC.element_to_be_clickable((By.XPATH,
                                                                                         "//*[@id='mat-dialog-title-0']")))
        var = h2Ele.location_once_scrolled_into_view
        h2Ele.click()


        # h2Ele1 = self.chromedriver.find_element(By.XPATH,
        #                                         "//*[@id='mat-dialog-title-0']")  # the element you want to scroll to
        # ActionChains(self.chromedriver).move_to_element(h2Ele1).perform()
        # h2Ele = h2Ele1.get_attribute("innerHTML")
        # Click close button on the new assignement created confirmation dialog
        # h2Ele = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']").get_attribute('innerHTML')
        # print("h2Ele111:" + h2Ele)
        """
        self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-0']/mat-dialog-actions/button").click()

        if (h2Ele == "Your Assignment is created"):
            print("create assignment test passed ")
            self.assertFalse("NewAssignment take previous date. Please create defect in JIRA",
                             False)
        else:
            print("create assignment duedate test pass ")
            self.assertTrue("NewAssignment is created", True)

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
