from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from openpyxl import load_workbook


class CommonDriver:
    SCREENSHOT_PATH = "reports/images/"
    browserName = "CHROME"   # CHROME | EDGE | FIREFOX

    def getDriver(self):
        print("Browser selected:", self.browserName)

        if self.browserName == "CHROME":
            driver = webdriver.Chrome()   # Selenium Manager auto-handles driver

        elif self.browserName == "EDGE":
            driver = webdriver.Edge()     # Auto-handled

        elif self.browserName == "FIREFOX":
            options = Options()
            driver = webdriver.Firefox(options=options)  # Auto-handled

        else:
            raise ValueError(f"Unsupported browser: {self.browserName}")

        driver.implicitly_wait(5)
        driver.maximize_window()
        return driver

    @staticmethod
    def read_data_from_excel(file_name, sheet_name):
        data_list = []
        wb = load_workbook(filename=file_name)
        sh = wb[sheet_name]

        for i in range(2, sh.max_row + 1):
            row = []
            for j in range(1, sh.max_column + 1):
                row.append(sh.cell(row=i, column=j).value)
            data_list.append(row)

        return data_list
