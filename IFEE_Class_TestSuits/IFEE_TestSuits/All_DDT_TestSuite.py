import os
import shutil
import time
import unittest
from datetime import datetime
# from HTMLTestRunner import HTMLTestRunner
from HTMLTestReports.HTMLTestRunner import HTMLTestRunner
from IFEE_TestSuits.SendMail import IFEESendEmail

from Utils.CommonDriver import CommonDriver
from Utils.CommonUtils import CommonUtils
from Utils.ZipFile import ZipFile
from DDT_IFEE.IFEE_Login_DDT import IFEE_LoginTest
from DDT_IFEE.IFEE_NewAssignment_DDT import NewAssignmentTest_DDT
from DDT_IFEE.IFEE_NewContent_DDT import NewContentTest_DDT

dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("reports/", ".html")
CommonUtils.removeFiles("reports/images", ".png")
CommonUtils.removeFiles(".", ".zip")
listOfBrowser = ["CHROME"]
# listOfBrowser = ["FIREFOX", "CHROME", "EDGE"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser
    DDT_IFEE_Login_Tcs = unittest.TestLoader().loadTestsFromTestCase(IFEE_LoginTest)
    DDT_IFEE_NewAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest_DDT)
    DDT_IFEE_NewContent_DDT_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewContentTest_DDT)
    DDTTestSuite = unittest.TestSuite(
        [DDT_IFEE_Login_Tcs, DDT_IFEE_NewAssignment_Tcs, DDT_IFEE_NewContent_DDT_Tcs,
         ])
    DDTSingleTestSuite = unittest.TestSuite([DDT_IFEE_NewContent_DDT_Tcs])

    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(dir + "\\Reports\IFEE_SanityTestSuit_Report_" + browser + "_" + today + ".html", "w")

    runner = HTMLTestRunner(stream=outfile, title='IFEE SanityTestSuit Report', description='Acceptance Tests')
    # runner = HTMLTestRunner.HTMLTestRunner(stream=outfile, title='IFEE SanityTestSuit Report', description='Acceptance Tests')

    # run the suite
    #runner.run(DDTTestSuite)
    runner.run(DDTTestSuite)
    outfile.close()

# only uncomment it is required send mail
#ZipFile().createZipFile()
print("Zip file is created")
time.sleep(2)
# yahooObj = IFEESendEmail()
# yahooObj.test_sendYahooMail()
# End of the zip file creation and send mail

# IFEESendEmail().test_sendYahooMail()
