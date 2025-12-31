import unittest
from Student_LoginPage_TC import LoginTest
from Student_LeftSideNav_TC import SideNavbarTest
from Student_SubmitAssignment_TC import SubmitAssignmentTest
from Student.Student_NewDiscussionpage_TC import NewDiscussionTest

Login_tcs=unittest.TestLoader().loadTestsFromTestCase(LoginTest)
SideNav_tcs=unittest.TestLoader().loadTestsFromTestCase(SideNavbarTest)
SubmitAssignment_tcs=unittest.TestLoader().loadTestsFromTestCase(SubmitAssignmentTest)
NewDiscussion_tcs=unittest.TestLoader().loadTestsFromTestCase(NewDiscussionTest)

sanityTestSuite=unittest.TestSuite([Login_tcs,SideNav_tcs,SubmitAssignment_tcs,NewDiscussion_tcs])
unittest.TextTestRunner(verbosity=2).run(sanityTestSuite)





