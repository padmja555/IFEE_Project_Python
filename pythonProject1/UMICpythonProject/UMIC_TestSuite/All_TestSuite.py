import os
import time
import unittest
from datetime import datetime
from HTMLTestRunner import HTMLTestRunner
# from HTMLTestReports.HTMLTestRunner import HTMLTestRunner

from Utils.CommonDriver import CommonDriver
from Utils.CommonUtils import CommonUtils
from UMIC.FiveLinks_TC import UMICLinkTest

dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("reports/", ".html")
CommonUtils.removeFiles("reports/images", ".png")
CommonUtils.removeFiles(".", ".zip")
listOfBrowser = ["CHROME"]
# listOfBrowser = ["FIREFOX", "CHROME", "EDGE"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser
    UMIC_Login_Tcs = unittest.TestLoader().loadTestsFromTestCase(UMICLinkTest)
    # DDT_IFEE_NewAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest_DDT)
    # DDT_IFEE_NewContent_DDT_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewContentTest_DDT)
    SanityTestSuite = unittest.TestSuite(
        [UMIC_Login_Tcs])

    SingleTestSuite = unittest.TestSuite([UMIC_Login_Tcs])

    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(dir + "\\Reports\"UMIC SanityTestSuite_Report_" + browser + "_" + today + ".html", "w")

    runner = HTMLTestRunner(stream=outfile, title='UMIC SanityTestSuit Report', description='Acceptance Tests')
    # runner = HTMLTestRunner.HTMLTestRunner(stream=outfile, title='IFEE SanityTestSuit Report', description='Acceptance Tests')

    # run the suite
    # runner.run(DDTTestSuite)
    runner.run(SingleTestSuite)
    outfile.close()
