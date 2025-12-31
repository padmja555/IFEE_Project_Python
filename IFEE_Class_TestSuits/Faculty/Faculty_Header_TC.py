from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as EC, wait
import unittest
from Utils.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait


class FacultyHeaderTest(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'
    UID = "Faculty"
    PWD = "Welcome@2022"

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def test_ProfileLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertFalse(result.text, 'Login into IFEE Profile link is not working. Please create defect in JIRA.')

    def test_IFEELogoutLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertTrue(result.text, 'Login into IFEE ')

    def test_ActionLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertFalse(result.text, 'Login into IFEE Profile link is not working. Please create defect in JIRA.')

    def test_NotificationLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertFalse(result.text, 'Login into IFEE Profile link is not working. Please create defect in JIRA.')

    def test_EyeLink(self):
        self.chromedriver.get("https://ifee-prod.web.app/login")
        # chromedriver.find_element(By.ID,"mat-input-0").click()
        self.chromedriver.find_element(By.ID, "mat-input-0").send_keys(self.UID)
        # chromedriver.find_element(By.ID,"mat-input-1").click()

        self.chromedriver.find_element(By.ID, "mat-input-1").send_keys(self.PWD)
        self.chromedriver.find_element(By.XPATH, "//span[@class='mat-button-wrapper']").click()
        time.sleep(2)
        # click on Student/Profile link
        # cdk-overlay-container
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/app-root/app-homepage/mat-sidenav-container/mat-sidenav-content/app-header/mat-toolbar/div/button[3]/span[1]/span[1]").click()

        # wait for the eleement - mat-focus-indicator mat-menu-item ng-star-inserted
        wait = WebDriverWait(self.chromedriver, 5)
        overlay_buttons = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//button[contains(@class, "mat-menu-item")]')))
        print("Logout button count: ", len(overlay_buttons))
        overlay_buttons[0].click()
        time.sleep(4)
        # self.chromedriver.find_element(By.XPATH, "//*[@id='mat-menu-panel-13']/div/span/button[3]/span").click()
        result = self.chromedriver.find_element(By.CLASS_NAME, "mat-card-title")
        print("Result Value:" + result.text)
        time.sleep(4)
        self.assertFalse(result.text, 'Login into IFEE Profile link is not working. Please create defect in JIRA.')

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

