import datetime
import unittest
import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By

from selenium.webdriver import Keys
from selenium.webdriver.common.devtools import devtools
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.common.exceptions import TimeoutException
from Utils.CommonDriver import CommonDriver


class NewAssignmentTestSpecification(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    # skiptest=0
    UID = "Faculty"
    PWD = "Welcome@2022"
    APPURL = "https://ifee-prod.web.app/login"
    TITLE1 = "Python Assignment "
    DESCRIPTION1 = "Python Assignment decscription details"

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
        fontSize = self.chromedriver.find_element(By.XPATH,
                                            "//input[@id='mat-input-3']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                         "//input[@id='mat-input-3']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                          "//input[@id='mat-input-3']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                           "//input[@id='mat-input-3']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                           "//input[@id='mat-input-3']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                "//input[@id='mat-input-3']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight=self.chromedriver.find_element(By.XPATH,"//input[@id='mat-input-3']").value_of_css_property(
            "line-height")

        if fontSize == "20px":
            self.assertFalse("Tittle fontSize did not mismatch Specification.", False)
        if (width != "946px"):
            self.assertFalse("Tittle width did not mismatch Specification.", False)
        if (height != "53px"):
            self.assertFalse("Tittle height did not mismatch Specification.", False)
        if (padding != "12px"):
            self.assertFalse("Tittle padding did not mismatch Specification.", False)

        if (borderradius != "4px"):
            self.assertFalse("Tittle borderradius did not mismatch Specification.", False)
        if lineheight != "29px":
            self.assertFalse("Tittle lineheight did not mismatch Specification.", False)

        # Enter description of the textbox
        self.chromedriver.find_element(By.XPATH, "//textarea[@placeholder='Describe yourself here...']").send_keys(desc)
        fontSize = self.chromedriver.find_element(By.XPATH,
                                            "//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                         "//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                          "//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                           "//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                           "//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                "//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight=self.chromedriver.find_element(By.XPATH,"//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "line-height")
        fontstyle=self.chromedriver.find_element(By.XPATH,"//textarea[@placeholder='Describe yourself here...']").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("Description fontSize did not mismatch Specification.", False)

        if lineheight != "29px":
            self.assertFalse("Description fontSize did not mismatch Specification.", False)

        if (width != "1096px"):
            self.assertFalse("Description width did not mismatch Specification.", False)
        if (height != "259px"):
            self.assertFalse("Description height did not mismatch Specification.", False)
        if (padding == "12px"):
            self.assertFalse("Description padding did not mismatch Specification.", False)
        #if (borderradius) != "4px":
            #self.assertFalse("Description border-radius did not mismatch Specification.", False)

        if fontstyle == "normal":
            pass
        else:
            self.assertFalse("Description fontSize did not mismatch Specification.", False)

        # Select the re-eualation button
        self.chromedriver.find_element(By.XPATH, "//input[@type='checkbox']").click()
        fontSize = self.chromedriver.find_element(By.XPATH,
                                            "//input[@type='checkbox']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                         "//input[@type='checkbox']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                          "//input[@type='checkbox']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                           "//input[@type='checkbox']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                           "//input[@type='checkbox']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                "//input[@type='checkbox']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        fontweight=self.chromedriver.find_element(By.XPATH,"//input[@type='checkbox']").value_of_css_property(
            "fontweightt")
        fontstyle=self.chromedriver.find_element(By.XPATH,"//input[@type='checkbox']").value_of_css_property(
            "fontstyle")
        if (fontSize != "12px"):
            self.assertFalse("re-eualation fontSize did not mismatch Specification.", False)
        if lineheight != "16px":
            self.assertFalse("re-eualation lineheight did not mismatch Specification.", False)
        if (width != "16px"):
            self.assertFalse("re-eualation width did not mismatch Specification.", False)
        if height != "16px":
            self.assertFalse("re-eualation height did not mismatch Specification.", False)

        if (padding != "12px"):
            self.assertFalse("re-eualation padding did not mismatch Specification.", False)

        if (borderradius != "4px"):
            self.assertFalse("re-eualation padding did not mismatch Specification.", False)
        #Upload the file
        remove_hidden_class = "document.evaluate('//app-file-upload/input', document, null, " \
                              "XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.classList.remove(" \
                              "'input-fileupload-hidden') "
        self.chromedriver.execute_script(remove_hidden_class)
        self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").send_keys("C:\\Downloadfile\\newfile.txt")
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//app-file-upload/input").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//app-file-upload/input").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//app-file-upload/input").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//app-file-upload/input").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//app-file-upload/input").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//app-file-upload/input").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        fontweight = self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").value_of_css_property(
            "fontweightt")
        fontstyle = self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").value_of_css_property(
            "fontstyle")
        fontweight= self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").value_of_css_property(
            "fontweight")

        if fontstyle != "48px":
            self.assertFalse("Upload the file fontstyle did not mismatch Specification.", False)

        if (width != "48px"):
            self.assertFalse("Upload the file padding did not mismatch Specification.", False)

        if (height != "45px"):
            self.assertFalse("rUpload the file height did not mismatch Specification.", False)

        if (borderradius != " 8px"):
            self.assertFalse("Upload the file borderradius did not mismatch Specification.", False)
        if (fontstyle != "normal"):
            self.assertFalse("Upload the file fontstyle did not mismatch Specification.", False)

        # due date
        wait = WebDriverWait(self.chromedriver, 10)
        date = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='mat-input-4']")))
        # duedate = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
        date.send_keys(duedate)
        print("set the date time and hours")
        for a in range(6):
            date.send_keys(Keys.ARROW_RIGHT)

        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//input[@id='mat-input-4']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//input[@id='mat-input-4']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//input[@id='mat-input-4']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//input[@id='mat-input-4']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//input[@id='mat-input-4']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//input[@id='mat-input-4']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        fontweight = self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-4']").value_of_css_property(
            "fontweightt")
        fontstyle = self.chromedriver.find_element(By.XPATH, "//app-file-upload/input").value_of_css_property(
            "fontstyle")

        if (width != "144px"):
            self.assertFalse("duedate width did not mismatch Specification.", False)
        if (height != "33px"):
            self.assertFalse("duedate height did not mismatch Specification.", False)

        if (padding != "4px,8px"):
            self.assertFalse("duedate padding did not mismatch Specification.", False)
        if (borderradius != "4px"):
            self.assertFalse("duedate borderradius did not mismatch Specification.", False)
        if (fontstyle != "normal"):
            self.assertFalse("duedate fontstyle did not mismatch Specification.", False)

        # Click on max score
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-assignments/mat-card/mat-card-content/div/div[2]/div/app-create-new-assignment/app-submission-assignment-form/form/mat-card/mat-card-content/div[4]/span[2]/mat-icon[1]").click()

        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-assignments/mat-card/mat-card-content/div/div[2]/div/app-create-new-assignment/app-submission-assignment-form/form/mat-card/mat-card-content/div[4]/span[2]/mat-icon[1]").click()
        time.sleep(4)

        # Click on the Create assignment
        self.chromedriver.find_element(By.XPATH, "//span[contains(text(),'Create Assignment')]").click()
        time.sleep(4)
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        fontweight = self.chromedriver.find_element(By.XPATH, "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "fontweightt")
        fontstyle = self.chromedriver.find_element(By.XPATH, "//span[contains(text(),'Create Assignment')]").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("Create assignment fontstyle did not mismatch Specification.", False)
        if lineheight != "29px":
            self.assertFalse("Create assignment lineheight did not mismatch Specification.", False)
        if (width != "163px"):
            self.assertFalse("Create assignment width did not mismatch Specification.", False)
        if (height == "29px"):
            self.assertFalse("Create assignment height did not mismatch Specification.", False)
        if (padding != "12px"):
            self.assertFalse("Create assignment padding did not mismatch Specification.", False)

        if (borderradius != "12px"):
            self.assertFalse("Create assignment borderradius did not mismatch Specification.", False)
        if (fontstyle != "normal"):
            self.assertFalse("Create assignment fontstyle did not mismatch Specification.", False)

        if fontweight != "400":
            self.assertFalse("Create assignment fontstyle did not mismatch Specification.", False)
        ''''
        if isTestPassed != True:
            self.assertFalse(" NewAssignment Specification is  Failed", True)
        else:
            self.assertTrue("NewAssignment Specification is  passed", True)
        '''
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


        if (h2Ele == "Your Assignment is created"):
            print("create assignment test passed ")
            self.assertFalse("NewAssignment specifications  Please create defect in JIRA",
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