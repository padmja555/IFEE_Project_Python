import datetime
import shutil

class ZipFile():
    SOURCEFOLDER = "C:\\Srasys-2023\\IFEE\\IFEE_Class_TestSuits\\IFEE_TestSuits\\Reports\\"
    TARGETFOLDER = "C:\\Srasys-2023\\IFEE\\IFEE_Class_TestSuits\\IFEE_TestSuits\\IFEE_Test_Reports_"

    def createZipFile(self):
        myDay = datetime.datetime.now().strftime('%m%d%Y')
        print("zip is started")
        shutil.make_archive( self.TARGETFOLDER + myDay, "zip", self.SOURCEFOLDER)
