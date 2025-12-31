from openpyxl import load_workbook
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.options import Options


class CommonDriver():
    CHROME = "C:/Driver1/chromedriver_win32/chromedriver.exe"
    EDGE = "C:/Driver1/edgedriver_win64/msedgedriver.exe"
    FIREFOX ="C:\\Driver1\\geckodriver-v0.32.0-win32\\geckodriver.exe"
    SCREENSHOT_PATH = 'reports/images/'
    browserName ="CHROME"
    def getDriver(self):
        print("CommonDriver.browserName:", self.browserName)
        if(self.browserName=="CHROME"):
            self.driver = webdriver.Chrome(self.CHROME)
        elif(self.browserName=="EDGE"):
              self.driver = webdriver.Edge(self.EDGE)
        elif(self.browserName =="FIREFOX"):
            options = Options()
            options.binary_location = r'C:\Users\padma.DESKTOP-ODC64OD\AppData\Local\Mozilla Firefox\firefox.exe'
            self.driver = webdriver.Firefox(executable_path="C:\\Driver1\\geckodriver-v0.32.0-win32\\geckodriver.exe",
                                              options=options)

        self.driver.implicitly_wait(5)
        self.driver.maximize_window()
        return self.driver