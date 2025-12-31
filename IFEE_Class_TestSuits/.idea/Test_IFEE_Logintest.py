

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest
import  HtmlTestRunner


class LoginTest(unittest.TestCase):
    UID="Student"
    PWD="Welcome@2022"
    CHROMEPATH="C:\\Driver1\\chromedriver_win32\\chromedriver.exe"

    @classmethod
    def setUp(self):
        self.chromedriver = webdriver.Chrome(self.CHROMEPATH)
        self.chromedriver.implicitly_wait(10)
        self.chromedriver.maximize_window()

    def test_Login_Valid(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()
        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        self.assertEqual("WELCOME TO IFEE", self.chromedriver.title, "webpage tittle is not matching")
        time.sleep(2)


    @classmethod
    def tearDown(self):
        self.chromedriver.close()
        self.chromedriver.quit()
        print("Test Completed")


if __name__ == "__main__":
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output=))
