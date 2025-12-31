"""
import zipfile

print("zip is started")
zipfile1 = zipfile.ZipFile('Attachment.zip', 'w')
zipfile1.write('uploadfile1.sri.txt', compress_type=zipfile.ZIP_DEFLATED)
zipfile1.write('uploadfile1.txt', compress_type=zipfile.ZIP_DEFLATED)

zipfile1.close()
"""
# zipfile1.write('IFEE_SanityTestSuit_Report_EDGE_2022-10-24_18-14-27.html', compress_type=zipfile.rename.ZIP_DEFLATED)
import os
import datetime
from datetime import datetime
"""
date = datetime.datetime.now().strftime("%m/%d/%Y %H:%M PM")
print("The Report date:", date)
# day = datetime.now().strftime('%Y-%m-%d')
# print("The Report Date:",day )
# file = open(dir + "\\Reports\IFEE_SanityTestSuit_Report_" + browser + "_" + date + ".html", "w")
"""


