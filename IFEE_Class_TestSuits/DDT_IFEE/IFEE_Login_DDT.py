import itertools
import ddt
from selenium import webdriver
from ddt import ddt,data,unpack,file_data
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from ddt import ddt,data,unpack,file_data
import time
import unittest

from Utils.CommonDriver import CommonDriver

@ddt
class IFEE_LoginTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    count =0
    id_iter = itertools.count()  # sequence counter (usually used for IDs)

    XLS_FILENAME="C:\\SeleniumPractice\\IFEE_Data_Sheet.xlsx"
    SHEET_NAME ="Login"

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()
        result = CommonDriver().read_data_from_excel(self.XLS_FILENAME, self.SHEET_NAME)
        print("results:", result)

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")
    @data(*CommonDriver().read_data_from_excel(XLS_FILENAME, SHEET_NAME))
    @unpack
    def test_IFEELogin(self,URL,UID,PWD):
        self._testMethodName = "test_IFEELogin_" + str(next(self.id_iter))
        print("testmethod :" + self._testMethodName)
        self.chromedriver.get(URL)
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(UID)

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(PWD)

        try:
            lognEle = self.chromedriver.find_element(By.XPATH, "//button[contains(@class,'mat-button-disabled')]")
            print("button is disabled:", lognEle.get_attribute("disabled"))
            if (lognEle.get_attribute("disabled")== "true"):
                print("I am inside if")
                self.assertTrue("Logn to IFEE working is expected", True)
                return
        except NoSuchElementException:
            print("Inside NoSuchElementException exception block...Please continue rest of the processing:")
            pass

        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)

        if (result.text == "Welcome to IFEE"):
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Login into IFEE Application ", True)
        elif (result.text == "Login into IFEE"):
            self.assertTrue("Sucessfuly not able to  Login into IFEE Application ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertFalse("Failed to  Login into IFEE Application ", False)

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

