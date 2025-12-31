from selenium import webdriver

from selenium.webdriver.common.by import By
import time
import unittest

from Utils.CommonDriver import CommonDriver


class LoginTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID="Student"
    PWD="Welcome@2022"
    INVAID_UID="Padmavathi"
    INVALID_PWD="Welcome@20221234"
    SPECIALCHAR_UID = "fdjlffg@#$%78"
    SPECIALCHAR_PWD="@#$%^&*()@20221234"

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def test_Login_Valid1(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)


    def test_Login_Valid(self):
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
            self.assertTrue("Sucessfuly Login into IFEE Application ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertTrue("Failed to  Login into IFEE Application ", False)

    # @unittest.skip("demonstrating skipping")
    def test_Login_InValid(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.INVALID_PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        if result.text == "Login into IFEE":
            self.assertFalse("Failed in Login to IFEE App as UID:" + self.UID + ",PWD:" + self.PWD, False)
        else:
            self.assertTrue("Sucessfully Logeed in", True)

    def test_Login_WrongPWD(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.INVALID_PWD)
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
        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        if result.text == "Login into IFEE":
            self.assertFalse("Failed in Login to IFEE App as UID:" + self.UID + ",PWD:" + self.PWD, False)
        else:
            self.assertTrue("Sucessfully Logeed in", True)

    # @unittest.skip("Temp skipping")
    def test_Login_WrongUIDPWD(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.INVAID_UID)
        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.INVALID_PWD)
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


