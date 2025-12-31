from selenium import webdriver
import selenium.webdriver.common.by
from selenium.webdriver.common.by import By
import time
import unittest
from Utils.CommonDriver import CommonDriver

class NewDiscussionTestSpecification(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Student"
    PWD = "Welcome@2022"
    CHROMEPATH = "C:\\Driver1\\chromedriver_win32\\chromedriver.exe"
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
        lineheight = self.chromedriver.find_element(By.XPATH, "//input[@id='mat-input-4']").value_of_css_property(
            "line-height")

        if fontSize == "20px":
            self.assertFalse("Tittle fontSize did not mismatch Specification.", False)
        if (width != "1152px"):
            self.assertFalse("Tittle width did not mismatch Specification.", False)
        if (height != "48px"):
            self.assertFalse("Tittle height did not mismatch Specification.", False)
        if (padding != "12px"):
            self.assertFalse("Tittle padding did not mismatch Specification.", False)

        if (borderradius != "4px"):
            self.assertFalse("Tittle borderradius did not mismatch Specification.", False)
        if lineheight != "29px":
            self.assertFalse("Tittle lineheight did not mismatch Specification.", False)

        # Enter the description in the textbox
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//textarea[@placeholder='Type your response here....']").send_keys(
            "This is testing in method .The python is language")
        time.sleep(2)
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight = self.chromedriver.find_element(By.XPATH,
                                                    "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "line-height")
        fontstyle = self.chromedriver.find_element(By.XPATH,
                                                   "//textarea[@placeholder='Type your response here....']").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("Description fontSize did not mismatch Specification.", False)

        if lineheight != "29px":
            self.assertFalse("Description fontSize did not mismatch Specification.", False)

        if (width != "1152px"):
            self.assertFalse("Description width did not mismatch Specification.", False)
        if (height != "289px"):
            self.assertFalse("Description height did not mismatch Specification.", False)
        if (padding == "12px"):
            self.assertFalse("Description padding did not mismatch Specification.", False)
        # if (borderradius) != "4px":
        # self.assertFalse("Description border-radius did not mismatch Specification.", False)

        if fontstyle == "normal":
            pass
        else:
            self.assertFalse("Description fontSize did not mismatch Specification.", False)

        # Click on the check box
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//input[@formcontrolname='isGeneral']").click()
        time.sleep(2)
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight = self.chromedriver.find_element(By.XPATH,
                                                    "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "line-height")
        fontstyle = self.chromedriver.find_element(By.XPATH,
                                                   "//input[@formcontrolname='isGeneral']").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        if lineheight != "29px":
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        if (width != "1152px"):
            self.assertFalse("checkbox width did not mismatch Specification.", False)
        if (height != "289px"):
            self.assertFalse("checkbox height did not mismatch Specification.", False)
        if (padding == "12px"):
            self.assertFalse("checkbox padding did not mismatch Specification.", False)
        # if (borderradius) != "4px":
        # self.assertFalse("Description border-radius did not mismatch Specification.", False)

        if fontstyle == "normal":
            pass
        else:
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//span[normalize-space()='Request']").click()
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                   "//span[normalize-space()='Request']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//span[normalize-space()='Request']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                 "//span[normalize-space()='Request']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                  "//span[normalize-space()='Request']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                  "//span[normalize-space()='Request']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                       "//span[normalize-space()='Request']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight = self.chromedriver.find_element(By.XPATH,
                                                     "//span[normalize-space()='Request']").value_of_css_property(
            "line-height")
        fontstyle = self.chromedriver.find_element(By.XPATH,
                                                    "//span[normalize-space()='Request']").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        if lineheight != "29px":
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        if (width != "1152px"):
            self.assertFalse("checkbox width did not mismatch Specification.", False)
        if (height != "289px"):
            self.assertFalse("checkbox height did not mismatch Specification.", False)
        if (padding == "12px"):
            self.assertFalse("checkbox padding did not mismatch Specification.", False)
        # if (borderradius) != "4px":
        # self.assertFalse("Description border-radius did not mismatch Specification.", False)

        if fontstyle == "normal":
            pass
        else:
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        time.sleep(3)
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//span[normalize-space()='Doubt']").click()
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//span[normalize-space()='Doubt']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//span[normalize-space()='Doubt']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//span[normalize-space()='Doubt']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//span[normalize-space()='Doubt']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//span[normalize-space()='Doubt']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//span[normalize-space()='Doubt']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight = self.chromedriver.find_element(By.XPATH,
                                                    "//span[normalize-space()='Doubt']").value_of_css_property(
            "line-height")
        fontstyle = self.chromedriver.find_element(By.XPATH,
                                                   "//span[normalize-space()='Doubt']").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        if lineheight != "29px":
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        if (width != "1152px"):
            self.assertFalse("checkbox width did not mismatch Specification.", False)
        if (height != "289px"):
            self.assertFalse("checkbox height did not mismatch Specification.", False)
        if (padding == "12px"):
            self.assertFalse("checkbox padding did not mismatch Specification.", False)
        # if (borderradius) != "4px":
        # self.assertFalse("Description border-radius did not mismatch Specification.", False)

        if fontstyle == "normal":
            pass
        else:
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

        time.sleep(3)
        # click on the start discussion
        self.chromedriver.find_element(selenium.webdriver.common.by.By.XPATH,
                                       "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").click()
        fontSize = self.chromedriver.find_element(By.XPATH,
                                                  "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "font-size")
        print("fontSize= ", fontSize)
        width = self.chromedriver.find_element(By.XPATH,
                                               "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH,
                                                "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor = self.chromedriver.find_element(By.XPATH,
                                                 "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH,
                                                 "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH,
                                                      "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        lineheight = self.chromedriver.find_element(By.XPATH,
                                                    "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "line-height")
        fontstyle = self.chromedriver.find_element(By.XPATH,
                                                   "//button[@class='mat-focus-indicator start-discussion-btn mat-raised-button mat-button-base']").value_of_css_property(
            "fontstyle")
        if fontSize != "18px":
            self.assertFalse("startdiscussion fontSize did not mismatch Specification.", False)

        if lineheight != "29px":
            self.assertFalse("startdiscussion fontSize did not mismatch Specification.", False)

        if (width != "137px"):
            self.assertFalse("startdiscussion width did not mismatch Specification.", False)
        if (height != "29px"):
            self.assertFalse("startdiscussion height did not mismatch Specification.", False)
        if (padding == "12px"):
            self.assertFalse("startdiscussion padding did not mismatch Specification.", False)
        # if (borderradius) != "4px":
        # self.assertFalse("Description border-radius did not mismatch Specification.", False)

        if fontstyle != "normal":
            pass
        else:
            self.assertFalse("checkbox fontSize did not mismatch Specification.", False)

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
        if (h2Ele == "Your discussion is started"):
            print("Your discussion is started ")
            self.assertFalse("discussion specifications  Please create defect in JIRA",
                             False)
        else:
            print("Your discussion is started ")
            self.assertTrue("Your discussion is startedd", True)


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
