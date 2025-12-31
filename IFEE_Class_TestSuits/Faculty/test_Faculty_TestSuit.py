import unittest
from Faculty_LoginPage_TC import LoginText
from Faculty_SideNav_TC import SideNavBarTest
from Faculty_NewAssignment_TC import NewAssignmentTest
from Faculty_NewContent_TC import NewContentTest


Login_tcs=unittest.TestLoader().loadTestsFromTestCase(LoginText)
SideNav_tcs=unittest.TestLoader().loadTestsFromTestCase(SideNavBarTest)
NewAssignment_tcs=unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest)
NewContent_tcs=unittest.TestLoader().loadTestsFromTestCase(NewContentTest)

sanityTestSuite=unittest.TestSuite([Login_tcs,SideNav_tcs,NewAssignment_tcs,NewContent_tcs])
unittest.TextTestRunner(verbosity=2).run(sanityTestSuite)


