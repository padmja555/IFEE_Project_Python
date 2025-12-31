import unittest

import HtmlTestRunner
# from HTMLTestRunner import HTMLTestRunner
import os


from Faculty_LoginPage_TC import LoginTest
from Faculty_SideNav_TC import SideNavbarTest
from Faculty_NewAssignment_TC import  NewAssignmentTest
# From Faculty_NewAssignment_TC import NewAssignmentTest
from Faculty_NewContent_TC import  NewContentTest
 

#get the directory path to output report file
dir = os.getcwd()
print("CurrentDirectory:" + dir)

Login_tcs=unittest.TestLoader().loadTestsFromTestCase(LoginTest)
SideNav_tcs=unittest.TestLoader().loadTestsFromTestCase(SideNavBarTest)
NewAssignment_tcs=unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest)
NewContent_tcs=unittest.TestLoader().loadTestsFromTestCase(NewContentTest)

sanityTestSuite=unittest.TestSuite([Login_tcs,SideNav_tcs,NewAssignment_tcs,NewContent_tcs])
# unittest.TextTestRunner(verbosity=2).run(sanityTestSuite)

# open the report file
outfile = open(dir + "\Student_TestSummary.html", "w")

# configure HTMLTestRunner options
# HtmlTestRunner.HTMLTestRunner(combine_reports=True).run(suite)

runner=HtmlTestRunner.HTMLTestRunner(output="C:\\Srasys-2023\\IFEE\\IFEE_Class_TestSuits\\Reports",
                                     combine_reports=True,
                                     report_name="IFEE Student TestSuit Report",
                                     add_timestamp=True,
                                     descriptions="IFEE Student Report"
                                     )
# runner = HTMLTestRunner.HTMLTestRunner(stream=outfile,title='IFEE Student Test Report', description='Sanity Tests')

# run the suite using HTMLTestRunner
runner.run(sanityTestSuite)


