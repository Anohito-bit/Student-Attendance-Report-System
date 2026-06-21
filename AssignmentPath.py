import os
import sys
path1=os.getcwd()

def path(sub,code):
    path2=os.path.abspath("AttendanceFile")
    sys.path.append(path2)
    import Attendance as AT
    AT.Studview(sub,code,path2)


def adpath(sub):
    path2=os.path.abspath("AttendanceFile")
    sys.path.append(path2)
    import Attendance as AT
    AT.Adview(sub,path2)





    

