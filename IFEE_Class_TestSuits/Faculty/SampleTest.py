import datetime
import time


import os
target="C:\\Srasys-2023\\Temp\\"
for a in os.listdir(target):
    if a.endswith(".html"):
        print("delating file:", a)
    if a.endswith(".png"):
        print("png fileName:", a)
    os.remove(os.path.join(target, a))
