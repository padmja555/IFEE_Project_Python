import os
import shutil
import time
import unittest
from datetime import datetime
# from HTMLTestRunner import HTMLTestRunner
from HTMLTestReports.HTMLTestRunner import HTMLTestRunner
from IFEE_TestSuits.SendMail import IFEESendEmail
from Student.Student_LoginPage_TC import LoginTest
from Student.Student_LeftSideNav_TC import StudentSideNavbarTest
from Student.Student_Header_TC import StudentHeader
from Student.Student_SubmitAssignment_TC import SubmitAssignmentTest
from Student.Student_NewDiscussionpage_TC import NewDiscussionTest
from Student.Student_ExistingDiscussion_TC import ExistingDiscussionTest
from Student.Student_LeftSideNav_Specification_TC import StudentSideNavBarSpecification
from Student.Student_NewDiscussion_Specification_TC import NewDiscussionTestSpecification
from Faculty.Faculty_LoginPage_TC import LoginText
from Faculty.Faculty_SideNav_TC import FacultySideNavBarTest
from Faculty.Faculty_Header_TC import FacultyHeaderTest
from Faculty.Faculty_NewAssignment_TC import NewAssignmentTest
from Faculty.Faculty_NewContent_TC import NewContentTest
from Faculty.Faculty_ListOfAssignment_TC import ListOfAssignment
from Faculty.Faculty_OnlineAssignment_TC import FacultyOnlineAssignment
from Faculty.Faculty_SideNav_Specification_TC import FacultySideNavBarSpecification
from Faculty.Faculty_NewAssignment_Specification_TC import NewAssignmentTestSpecification
from Utils.CommonDriver import CommonDriver
from Utils.CommonUtils import CommonUtils
from Utils.ZipFile import ZipFile
from DDT_IFEE.IFEE_Login_DDT import IFEE_LoginTest
from DDT_IFEE.IFEE_NewAssignment_DDT import NewAssignmentTest_DDT

dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("reports/", ".html")
CommonUtils.removeFiles("reports/images", ".png")
CommonUtils.removeFiles(".",  ".zip")
listOfBrowser = ["CHROME" ]
#listOfBrowser = ["FIREFOX", "CHROME", "EDGE"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser

    StudentLogin_Tcs = unittest.TestLoader().loadTestsFromTestCase(LoginTest)
    StudentLeftSideNavbar_Tcs = unittest.TestLoader().loadTestsFromTestCase(StudentSideNavbarTest)
    StudentHeader_Tcs = unittest.TestLoader().loadTestsFromTestCase(StudentHeader)
    StudentSubmitAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(SubmitAssignmentTest)
    ExistingDiscussionTest_Tcs = unittest.TestLoader().loadTestsFromTestCase(ExistingDiscussionTest)
    StudentNewDiscussion_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewDiscussionTest)
    StudentLeftSideNavbar_Tcs = unittest.TestLoader().loadTestsFromTestCase(StudentSideNavBarSpecification)
    StudenNewDiscussion_Specification_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewDiscussionTestSpecification)
    FacultyLogin_Tcs = unittest.TestLoader().loadTestsFromTestCase(LoginText)
    FacultySideNavbar_Tcs = unittest.TestLoader().loadTestsFromTestCase(FacultySideNavBarTest)
    FacultyHeader_Tcs = unittest.TestLoader().loadTestsFromTestCase(FacultyHeaderTest)
    FacultyNewAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest)
    FacultyNewContent_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewContentTest)
    FacultyListOfAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(ListOfAssignment)
    FacultyOnlineAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(FacultyOnlineAssignment)
    FacultySideNavBarSpecification_Tcs = unittest.TestLoader().loadTestsFromTestCase(FacultySideNavBarSpecification)
    FacultyNewAssignment_Specification_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTestSpecification)
    DDT_IFEE_Login_Tcs = unittest.TestLoader().loadTestsFromTestCase(IFEE_LoginTest)
    DDT_IFEE_NewAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest_DDT)

    sanityTestSuite = unittest.TestSuite(
        [StudentLogin_Tcs, StudentLeftSideNavbar_Tcs, ExistingDiscussionTest_Tcs, StudentSubmitAssignment_Tcs,
         StudentNewDiscussion_Tcs, StudentHeader_Tcs,
         FacultyLogin_Tcs, FacultySideNavbar_Tcs, FacultyHeader_Tcs,FacultyNewAssignment_Tcs, FacultyNewContent_Tcs,
         FacultyListOfAssignment_Tcs, FacultyOnlineAssignment_Tcs,DDT_IFEE_Login_Tcs,DDT_IFEE_NewAssignment_Tcs,
         ])
    functionalTestSuite = unittest.TestSuite(
        [FacultyLogin_Tcs, FacultySideNavbar_Tcs, FacultyNewAssignment_Tcs, FacultyNewContent_Tcs])
    masterTestSuite = unittest.TestSuite(
        [StudentLogin_Tcs, StudentLeftSideNavbar_Tcs, StudentSubmitAssignment_Tcs, StudentNewDiscussion_Tcs])
    singleTestSuite = unittest.TestSuite([StudentLeftSideNavbar_Tcs,FacultySideNavBarSpecification_Tcs,FacultyNewAssignment_Specification_Tcs,
                                          StudenNewDiscussion_Specification_Tcs])
    DDtTestSuite = unittest.TestSuite([DDT_IFEE_Login_Tcs,DDT_IFEE_NewAssignment_Tcs])
    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(dir + "\\Reports\IFEE_SanityTestSuit_Report_" + browser + "_" + today + ".html", "w")

    runner = HTMLTestRunner(stream=outfile, title='IFEE SanityTestSuit Report', description='Acceptance Tests')
    # runner = HTMLTestRunner.HTMLTestRunner(stream=outfile, title='IFEE SanityTestSuit Report', description='Acceptance Tests')

    # run the suite
    #runner.run(sanityTestSuite)
    # runner.run(masterTestSuite)
    #runner.run(singleTestSuite)
    runner.run(singleTestSuite)
    #runner.run(singleTestSuite)
    outfile.close()
    """
    for a in myDictionary.keys():
        print(a + " =>" + myDictionary[a])
        runner.DEFACULT_TITLE = myDictionary[a]


        def switch(a):
            if a == "sanityTestSuite":
                runner.run(sanityTestSuite)
            elif a == "masterTestSuite":
                runner.run(masterTestSuite)
            elif a == "singleTestSuite":
                runner.run(singleTestSuite)
    outfile.close()
    """
    '''


# only uncomment it is required send mail
ZipFile().createZipFile()
print("Zip file is created")
time.sleep(30)
yahooObj = IFEESendEmail()
yahooObj.test_sendYahooMail()
# End of the zip file creation and send mail

# IFEESendEmail().test_sendYahooMail()
'''