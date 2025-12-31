import datetime
import itertools
import unittest
import time

import ddt
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from ddt import ddt,data,unpack,file_data

from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.common.exceptions import TimeoutException
from Utils.CommonDriver import CommonDriver

@ddt
class NewAssignmentTest_DDT(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    count =0
    id_iter = itertools.count()  # sequence counter (usually used for IDs)

    # skiptest=0
    """
    UID = "Faculty"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"
   
    title="java script"
    desc = "Java script is script language"
    """
    UPLOADFILE="C:\\Downloadfile\\newfile.txt"

    @classmethod
    def setUpClass(self):
        print("setup")
        self.chromedriver = CommonDriver().getDriver()
        next(self.id_iter)
        #result = CommonDriver().read_data_from_excel(self.XLS_FILENAME, self.SHEET_NAME)
        #print("results:", result)

    def setUp(self):
        #self.count=next(self.id_iter)

        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def loginApp(self,APPURL,UID, PWD):
        self.chromedriver.get(APPURL)
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)

    def expandPython_clickSubmitAssign(self):
        ####Expand python link
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[2]/app-mat-list-item[1]/mat-expansion-panel/mat-expansion-panel-header/span[1]/mat-icon").click()
        time.sleep(5)
        # Click on the Assignment page
        self.chromedriver.find_element(By.XPATH,
                                       "(//div[@class='mat-list-item-content'][normalize-space()='Assignments'])[1]").click()

        # click on the New Assignment
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//span[normalize-space()='New Assignment']").click()
        time.sleep(5)
        # Click on the Submission button
        self.chromedriver.find_element(By.XPATH,
                                       "//mat-card-content[normalize-space()='Submission Assignment']").click()


    def createAssignment(self, title, desc, duedate):
        # Click on Tittle of the Assignment

        self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-3']").send_keys(title)

        time.sleep(7)
        # Enter description of the textbox
        self.chromedriver.find_element(By.XPATH, "//textarea[@placeholder='Describe yourself here...']").send_keys(desc)
        # Select the re-eualation button
        self.chromedriver.find_element(By.XPATH, "//input[@type='checkbox']").click()

        # Upload the file
        remove_hidden_class = "document.evaluate('//app-file-upload/input', document, null, " \
                              "XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.classList.remove(" \
                              "'input-fileupload-hidden') "
        self.chromedriver.execute_script(remove_hidden_class)
        self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").send_keys(self.UPLOADFILE)

        # due date
        wait = WebDriverWait(self.chromedriver, 5)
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
        time.sleep(3)

        # Click on the Create assignment
        self.chromedriver.find_element(By.XPATH, "//span[contains(text(),'Create Assignment')]").click()

    @data(*CommonDriver().read_data_from_excel("C:\\SeleniumPractice\\IFEE_Data_Sheet.xlsx", "NewAssignmentCreation"))
    @unpack
    def test_NewAssignment(self, APPURL, UID, PWD, TITLE, DESC, DUEDAYS,ExpectedResults,Reasons):
        self._testMethodName ="test_NewAssignment_"+str(next(self.id_iter))
        print("testmethod :" + self._testMethodName)
        print("description lengt:",len(str(DESC)))
        self.loginApp(APPURL,UID,PWD)
        dueDate = (datetime.datetime.now() + datetime.timedelta(days=DUEDAYS)).strftime("%m/%d/%Y %H:%M PM")
        print("duedate + 15 : " ,dueDate)
        #dueDate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
        today = datetime.date.today().strftime("%m/%d/%Y %H:%M PM")
        print("current date", today)
        #dueDate= today + datetime.timedelta(days=3)
        print("dueDate:", dueDate)
        if (dueDate >= today):
            print("dueDate is greater than today:")
        elif dueDate < today:
            print("dueDate is  less than today date :")
        #self.assertFalse("today data is printed ", False)
        time.sleep(5)
        self.expandPython_clickSubmitAssign()
        self.createAssignment(TITLE, DESC, dueDate)
        time.sleep(5)

        h2Ele1 = self.chromedriver.find_element(By.XPATH, "//*[@id='mat-dialog-title-0']")  # the element you want to scroll to
        ActionChains(self.chromedriver).move_to_element(h2Ele1).perform()
        h2Ele=h2Ele1.get_attribute("innerHTML")
        time.sleep(5)
        print("h2Ele111:" + h2Ele)
        print("Lenth of title:",len(TITLE))
        print("length of description:", len(DESC))
        if (dueDate > today):
            print("dueDate is greater todaydate")
        if (h2Ele == "Your Assignment is created"
                and len(TITLE) <=150  and  len(DESC)<=2500
            and (dueDate > today)):
            print("create assignment test passed ")
            self.assertTrue("NewAssignment is created ", True)
        else:
            print('create assignment test failed ')
            error = "Test case is failed. As it did not meet requirments."
            if (len(TITLE) >150):
                error = error + "Title is more than 150 characters."
            elif (len(DESC)>2500):
                error = error + "Description is more than 2500 characters."
            elif (dueDate < today):
                error = error +  "<br> New Assignment is created with  past duedate."
            error = error + " Please create a defect in JIRA"
            self.assertFalse(error, False)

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
