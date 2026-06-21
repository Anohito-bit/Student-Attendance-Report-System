import os
import sys
import AssignmentPath as AP
import Maintenance as Main


spath=os.path.abspath("StudentCourses")
sys.path.append(spath)
spath1=os.path.join(spath,"Courses.txt")
f=open(spath1,"r")
cosr=f.readlines()
courseid=cosr[0].strip("\n").split(",")
courses =cosr[1].strip("\n").split(",")



def start():
    loop=True
    while loop:
        os.system("cls")
        print("Welcome to attendance system.")
        print()
        path=os.path.abspath("Database")    
        sys.path.append(path)
        Ttxt=os.path.join(path,"Teacher.txt")
        Stxt=os.path.join(path,"Student.txt")
        Tf=open(Ttxt,"r")
        Sf=open(Stxt,"r")
        Tcheck=Tf.readlines()
        Scheck=Sf.readlines()
        Tf.close()
        Sf.close()
        lop=True
        while lop:
            cd=input("Please enter your access code <Q>uit\n")
            if cd.upper()=="Q":
                lop=False
                loop=False
            elif cd+"\n" in Tcheck and cd!="":
                admin()
                lop=False
            elif cd+"\n" in Scheck and cd!="":
                global code
                print()
                lp=True
                while lp:
                    code=input("Please enter your student ID\n")
                    if len(code)==7 and code.isdigit():
                        lp=False
                    else:
                        input("Invalid Student ID. Press enter to retry...")
                student()
                lop=False
            else:
                lop=False
                input("Invalid access code. Try again...")
                print()


def student():
    loop=True
    while loop:
        os.system("cls")
        print("-"*60)
        print("Student Attendance System - Main Menu")
        print("-"*60)
        print("Student View")
        print("-"*60)
        print("1. Student Attendance View")
        print("2. Sign-in")
        print()
        print("-"*60)
        print()
        lop=True
        while lop:
            opt=input("Option <Q>uit : ").upper()
            print()
            if opt=="Q":
                lop=False
                loop=False
            elif opt=="1":
                studview()
                print()
                lop=False
            elif opt=="2":
                p=os.path.abspath("AttendanceFile")
                sys.path.append(p)
                import Attendance as AT
                AT.studadd(code,p)
                lop=False
            else:
                lop=False
                input("Invalid option entered. Press any key to retry...\n")
        

            

def studview():
    step=1
    loop=True
    while loop:
        if step==1:
            os.system("cls")
            print("-"*60)
            print("Student Personal Attendance Record")
            print("-"*60)
            print("Enter Student ID of the student".ljust(40)+"<B>ack\n%s"%code)
            course=input("Enter course that you want to view".ljust(40)+"<Q>uit\n").upper()
            if course in courseid:
                cos=courseid.index(course)
                step+=1
            elif course in courses:
                cos=courses.index(course)
                step+=1
            elif course=="Q":
                step=99
            else:
                input("Invalid course. Press any key to retry...\n")
                
        if step==2:
            print()
            sub=courseid[cos]
            AP.path(sub,code)
            step+=1
            print()

        if step==3:
            opt=input("Press enter to check for other course or <Q>uit\n")
            if opt.upper()=="Q":
                step=99
            else:
                step=1
                

        if step==99:
            loop=False
    print()





def admin():
    loop=True
    while loop:
        os.system("cls")
        print("-"*60)
        print("Student Attendance System - Main Menu")
        print("-"*60)
        print("Admin View")
        print("-"*60)
        print("1. Student Attendance View")
        print("2. System Maintanence")
        print("3. Student Attendance Maintenance (CRUD)")
        print("4. Bulk Attendance Loading")
        print("5. Reports")
        print()
        print("-"*60)
        print()
        lop=True
        while lop:
            opt=input("Option <Q>uit : ").upper()
            print()
            if opt=="Q":
                lop=False
                loop=False
                print()
            elif opt=="1":
                global code
                lp=True
                while lp:
                    os.system("cls")
                    print("-"*60)
                    print("Student Personal Attendance Record")
                    print("-"*60)
                    code=input("Enter Student ID of the student".ljust(40)+"<B>ack\n")
                    if len(code)==7 and code.isdigit():
                        lp=False
                        studview()
                    elif code.upper()=="B": 
                        lp=False
                    else:
                        input("Invalid Student ID. Press enter to retry...")
                lop=False
            elif opt=="2":
                p=os.path.abspath("AttendanceFile")
                Main.smain(spath,courseid,p)
                print()
                lop=False
            elif opt=="3":
                Main.attgen()
                lop=False
                print()
            elif opt=="4":
                adview()
                print()
                lop=False
            elif opt=="5":
                Main.report()
                print()
                lop=False
            else:
                lop=False
                input("Invalid option entered. Press any key to retry...\n")
        



def adview():
    step=1
    loop=True
    while loop:
        if step==1:
            os.system("cls")
            print("-"*60)
            print("Course Selection for Attendance Checking")
            print("-"*60)
            course=input("Enter course that you want to view >> ").upper()
            if course in courseid:
                cos=courseid.index(course)
                step+=1
            elif course in courses:
                cos=courses.index(course)
                step+=1
            elif course=="Q":
                step=99
            else:
                input("Invalid course. Press any key to retry...\n")

        if step==2:
            print()
            sub=courseid[cos]
            AP.adpath(sub)
            step+=1
            print()

        if step==3:
            os.system("cls")
            print("-"*60)
            print("Student Attendance View")
            print("-"*60)
            opt=input("Press any key to check for other course or <Q>uit\n")
            if opt.upper()=="Q":
                step=99
            else:
                step=1

        if step==99:
            loop=False
            
    print()
    
            
    
    



    






















start()
        
        
        


















































    
