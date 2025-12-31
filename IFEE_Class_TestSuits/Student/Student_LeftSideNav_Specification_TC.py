
import time
import unittest

from selenium.webdriver.common.by import By

from Utils.CommonDriver import CommonDriver


class StudentSideNavBarSpecification(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Student"
    PWD = "Welcome@2022"
    APPURL ="https://ifee-prod.web.app/login"


    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()
    def setUp(self):
        print("I am set up")
    def LoginApp(self):
        self.chromedriver.get(self.APPURL)
        # driver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # driver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()

    def test_HomePageLink(self):
        self.LoginApp()
        fontSize=self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Home Page')]").value_of_css_property("font-size")
        print("fontSize= " , fontSize)
        width = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Home Page')]").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Home Page')]").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor= self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Home Page')]").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Home Page')]").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Home Page')]").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        if (fontSize == "18px"):
            print("Fontsize Passed")
            isTestPassed= True
        else:
            print("Fontsize Failed")
            isTestPassed = False
        if  (width == "152px"):
            print("Width passed")
            isTestPassed = True
        else:
            print("width Failed")
            isTestPassed = False
        if (height =="53px"):
            print("height passed")
            isTestPassed= True
        else:
            print("height Failed")
            isTestPassed = False
        if (padding=="12px 24px"):
            print("padding passed")
            isTestPassed= True
        else:
            print("padding Failed")
        if (borderradius=="4px"):
            print("borderradius passed")
            isTestPassed= True
        else:
            print("borderradius Failed")

        if (isTestPassed==True):
            self.assertTrue("Home page Specification is  passed", True)
        else:
            self.assertFalse("Home page Specification is  Failed", True)
    time.sleep(5)
    def test_SettingLink(self):
            self.LoginApp()
            fontSize= self.chromedriver.find_element(By.XPATH, "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "fontSize")
            print("fontSize ", fontSize)
            width = self.chromedriver.find_element(By.XPATH, "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "width")
            print("width= ", width)
            height = self.chromedriver.find_element(By.XPATH, "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "height")
            print("hieght= ", height)
            bgColor = self.chromedriver.find_element(By.XPATH, "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "Color")
            print("Color= ", bgColor)
            padding = self.chromedriver.find_element(By.XPATH, "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "padding")
            print("padding= ", padding)
            borderradius = self.chromedriver.find_element(By.XPATH,
                                                    "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "borderradius")
            print("border-radius= ", borderradius)
            fontfamily =self.chromedriver.find_element(By.XPATH,
                                                    "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav/div/app-sidenav/div/div/div/mat-nav-list[1]/app-mat-list-item[2]/div/a/div").value_of_css_property(
                "fontfamily")
            print("font-family= ", fontfamily)

            if (fontSize == "18px"):
                print("Fontsize Passed")
                isTestPassed1 = True
            else:
                print("Fontsize Failed")
                isTestPassed1 = False
            if (width == "116px"):
                print("Width passed")
                isTestPassed1 = True
            else:
                print("width Failed")
                isTestPassed1 = False
            if (height == "29px"):
                print("height passed")
                isTestPassed1 = True
            else:
                print("height Failed")
                isTestPassed1 = False
            if (padding == "12px 24px"):
                print("padding passed")
                isTestPassed1 = True
            else:
                print("padding Failed")
            if (borderradius == "4px"):
                print("borderradius passed")
                isTestPassed1 = True
            else:
                print("borderradius Failed")
            if (fontfamily == "Inter"):
                print("fontfamilypassed")
                isTestPassed1 = True
            else:
                print("fontfamily Failed")

            if (isTestPassed1 == True):
                self.assertTrue("Setting Link page Specification is  passed", True)
            else:
                self.assertFalse("Setting Link page Specification is  Failed", True)

    def test_InstituteLink(self):
        self.LoginApp()
        fontSize=self.chromedriver.find_element(By.XPATH,"//div[contains(text(),'Institute')]").value_of_css_property("font-size")
        print("fontSize= " , fontSize)
        width = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Institute')]").value_of_css_property(
            "width")
        print("width= ", width)
        height = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Institute')]").value_of_css_property(
            "height")
        print("hieght= ", height)
        bgColor= self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Institute')]").value_of_css_property(
            "Color")
        print("Color= ", bgColor)
        padding = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Institute')]").value_of_css_property(
            "padding")
        print("padding= ", padding)
        borderradius = self.chromedriver.find_element(By.XPATH, "//div[contains(text(),'Institute')]").value_of_css_property(
            "borderradius")
        print("border-radius= ", borderradius)
        if (fontSize == "18px"):
            print("Fontsize Passed")
            isTestPassed= True
        else:
            print("Fontsize Failed")
            isTestPassed = False
        if  (width == "152px"):
            print("Width passed")
            isTestPassed = True
        else:
            print("width Failed")
            isTestPassed = False
        if (height =="53px"):
            print("height passed")
            isTestPassed= True
        else:
            print("height Failed")
            isTestPassed = False
        if (padding=="12px 24px"):
            print("padding passed")
            isTestPassed= True
        else:
            print("padding Failed")
        if (borderradius=="4px"):
            print("borderradius passed")
            isTestPassed= True
        else:
            print("borderradius Failed")

        if (isTestPassed==True):
            self.assertTrue("InstituteLink Specification is  passed", True)
        else:
            self.assertFalse("InstituteLinkSpecification is  Failed", True)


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









        

