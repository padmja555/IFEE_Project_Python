from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest
from Utils.CommonDriver import CommonDriver
class LoginText(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Faculty"
    PWD = "Welcome@2022"
    INVAID_UID = "padjl@344$#"
    INVAID_PWD = "Welcome@2022123456"
    # EDGEDRIVER_PATH = "C:\\Driver1\\edgedriver_win32\\msedgedriver"
    @classmethod
    def setUpClass(self):
        self.chromedriver =CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def test_Login_ValidUIDPWD(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("\n Result Value:" + result.text)
        # self.assertEqual(result.text, 'Welcome to IFEE')
        if (result.text == "Welcome to IFEE"):
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Login into FEE Application ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertTrue("Failed to  Login into IFEE Application ", False)

    def test_Login_WrongPWD(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.INVAID_PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        if result.text == "Login into IFEE":
            self.assertFalse("Failed in Login to IFEE App as UID:" + self.UID + ",PWD:" + self.PWD, False)
        else:
            self.assertTrue("Sucessfully Logeed in", True)

    def test_Login_WrongUID(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.INVAID_UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)

    def test_Login_WrongUIDPWD(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.INVAID_UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.INVAID_PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        if result.text == "Login into IFEE":
            self.assertFalse("Failed in Login to IFEE App as UID:" + self.UID + ",PWD:" + self.PWD, False)
        else:
            self.assertTrue("Sucessfully Logeed in", True)
    def test_Login_SpecialCharUIDPWD(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.SPECIALCHAR_UID)

        # Padma- TODO-CheckLogin Button is Enable or not and Proceed To Click
        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.SPECIALCHAR_PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        if result.text == "Login into IFEE":
            self.assertFalse("Failed in Login to IFEE App as UID:" + self.UID + ",PWD:" + self.PWD, False)
        else:
            self.assertTrue("Sucessfully Logeed in", True)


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


