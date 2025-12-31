import os
class CommonUtils():

    def removeFiles(dirPath, fileType):
        # print("dirpPth:",dirPath)
        filelist = [ f for f in os.listdir(dirPath) if f.endswith(fileType) ]
        for f in filelist:
            # print("file deleting dirpPth:", dirPath + f)
            os.remove(os.path.join(dirPath, f))
