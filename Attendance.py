import os
import sys
import Maintenance as Main

spath=os.path.abspath("StudentCourses")
sys.path.append(spath)
spath1=os.path.join(spath,"Courses.txt")
f=open(spath1,"r")
cosr=f.readlines()
courseid=cosr[0].strip("\n").split(",")
courses =cosr[1].strip("\n").split(",")


def Studview(sub,code,path2):
    spath=os.path.abspath("StudentCourses")
    sys.path.append(spath)
    spath1=os.path.join(spath,"Courses.txt")
    f=open(spath1,"r")
    cosr=f.readlines()
    courseid=cosr[0].strip("\n").split(",")
    courses =cosr[1].strip("\n").split(",")
    os.system("cls")
    print("-"*60)
    print("Student Personal Attendance Record")
    print("-"*60)
    print("%s|%s"%(sub,courses[courseid.index(sub)]))
    print("-"*60)
    path=os.path.join(path2,sub)
    sys.path.append(path)
    available=[]
    for no in range (1,13):
        txtpath1=[sub+"_",str(no),".txt"]
        txtpath2="".join(txtpath1)
        txt=os.path.join(path,txtpath2)
        available.append(txt)
        
    check=[]
    no=1
    for txt in available:
        f=open(txt,"r")
        att=f.readlines()
        f.close()
        check=[]
        for line in att:
            if line.find(code)!=-1:
                check.append(1)
                line2=line.strip("\n").split("|")
                l0=line2[0]
                l1=line2[1]
                l2=line2[2]
                l3=line2[3]
                l4=line2[4]
                l5=line2[5]
                print(str(no).ljust(4)+l1.ljust(9)+l2.ljust(50)+l3.ljust(11)+l4.ljust(12)+l5.ljust(11))
                no+=1

    if sum(check)==0:
        print("No Attendance Record Found.")
        
                

    print()
    


        
def Adview(sub,path2):
    spath=os.path.abspath("StudentCourses")
    sys.path.append(spath)
    spath1=os.path.join(spath,"Courses.txt")
    f=open(spath1,"r")
    cosr=f.readlines()
    courseid=cosr[0].strip("\n").split(",")
    courses =cosr[1].strip("\n").split(",")
    os.system("cls")
    path=os.path.join(path2,sub)
    sys.path.append(path)
    available=os.listdir(path)
    limit=len(available)
    no=1
    while no<10232:
        os.system("cls")
        txtpath1=[sub+"_",str(no),".txt"]
        txtpath2="".join(txtpath1)
        txt=os.path.join(path,txtpath2)
        f=open(txt,"r")
        att=f.readlines()
        f.close()
        print("-"*100)
        print("Student Attendance(%s)(Week %s)"%(courses[courseid.index(sub)],str(no)))
        print("-"*100)
        for line in att:
            line2=line.strip("\n").split("|")
            l0=line2[0]
            l1=line2[1]
            l2=line2[2]
            l3=line2[3]
            l4=line2[4]
            l5=line2[5]
            print(l0.ljust(4)+l1.ljust(9)+l2.ljust(50)+l3.ljust(11)+l4.ljust(12)+l5.ljust(11))
                  
        print()
        print("<F>irst <N>ext <P>revious <L>ast Page or skip to page No. or <Q>uit")
        print("-"*100)
        lop=True
        while lop:
            opt=(input("Option >> ")).upper()
            if opt=="F":
                no=1
                lop=False
            elif opt=="N":
                if no+1>=limit+1:
                    no=1
                else:
                    no+=1
                lop=False
            elif opt=="P":
                if no==1:
                    no=limit
                else:
                    no-=1
                lop=False
            elif opt=="L":
                no=limit
                lop=False
            elif opt.isdigit():
                if int(opt) in list(range(1,limit+1)):
                    no=int(opt)
                    lop=False
                else:
                    input("Invalid option. Press any key to retry...")
                    print()
            elif opt=="Q":
                lop=False
                no=9999999
            else:
                input("Invalid option. Press any key to retry...")
                print()
                
                    
                      



def gen(txt,clas,time,value):
    f1=open
    f=open(txt,"w")
    f.write("No|ID|Name|Status|Date|Time|%s|%s|%s"%(clas,time,value))
    f.close()
    



def add(attpath,sub,txt,date0):
    os.system("cls")
    print("-"*60)
    print("Attendance Adding System")
    print("-"*60)
    f=open(txt,"r+")
    att=f.readlines()
    attstr="".join(att).upper()
    subtxt=[sub,"_1.txt"]
    subpath="".join(subtxt)
    path=os.path.join(attpath,subpath)
    f0=open(path,"r")
    att0=f0.readlines()
    f0.close()
    timecheck=att0[0].split("|")[-2]
    no=1
    loop=True
    while loop:
        if no==1:
            stud=input("Enter Student ID (Only numbers)".ljust(50)+"<B>ack <Q>uit to stop: ")
            if stud.isdigit():
                if len(stud)==7:
                    if attstr.find(stud)!=-1:
                        input("Student ID exists. Maybe you type wrongly?")
                    else:
                        no+=1
                else:
                    input("Invalid student ID. Press enter to retry...")
            else:
                if stud.upper()=="Q":
                    no=99
                elif stud.upper()=="B":
                    no=1
                else:
                    input("Invalid student ID. Press enter to retry...")

    
        if no==2:
            name=input("Enter Name".ljust(50)+"<B>ack <Q>uit to stop: ")
            if name.upper()=="Q":
                no=99
            elif name.upper()=="B":
                no-=1
            else:
                checklst=[]
                numbers=["%s"%x for x in list(range(1,10))]
                for check in numbers:
                    if name.find(check)!=-1:
                        checklst.append(1)
                    else:
                        pass
                if sum(checklst)==0:
                    no+=1
                else:
                    input("Invalid name entered. Press enter to retry...")



        if no==3:
            if len(att)>1:
                line1=att[1].split("|")[4]
                date=line1
            else:
                date=date0
            print("Session Date".ljust(70),": %s"%date) 
            no+=1


        if no==4:
            time=input("Enter Student Sign-In Time (XX:XX:XX AM/PM)".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            if time.upper()=="Q":
                no=99
            elif time.upper()=="B":
                no-=1
            elif len(time)==11 or len(time)==10:
                timelst=list(range(1,6))+list(range(8,13))
                amlst=list(range(8,12))
                pmlst=list(range(1,6))+list(range(12,13))
                if time.count(":")==2 and time[:2].isdigit() and time[3:5].isdigit() \
                   and time[6:8].isdigit() and  time[-2:] in ["AM","PM"]:
                    if int(time[:2]) in timelst:
                        if int(time[:2]) in amlst and time[-2:]=="PM" or \
                           int(time[:2]) in pmlst and time[-2:]=="AM":
                            input("Invalid time1. Press enter to retry...")
                        else:
                            timecheck1=timecheck.split(":")
                            if timecheck1[-1][-2:]=="AM":
                                hour0=int(timecheck1[0])
                                mins0=int(timecheck1[1])
                            else:
                                hour0=int(timecheck1[0])+12
                                mins0=int(timecheck1[1])
                                
                            time.split(":")
                            if time[-2:]=="AM":
                                hour=int(time[:2])
                                mins=int(time[3:5])
                                secs=int(time[6:8])
                            else:
                                hour=int(time[:2])+12
                                mins=int(time[3:5])
                                secs=int(time[6:8])
                                
                            total0=hour0*60*60+mins0*60
                            total=hour*60*60+mins*60+secs
                            late=total-total0
                            
                            halfhour=30*60
                            half=(int(att0[0].strip("\n")[-1])/2)*60*60
                            if late>half:
                                statu="Absent"
                            elif late>halfhour:
                                statu="Late"
                            else:
                                statu="Joined"

                            no+=1
                    else:
                        input("Invalid time. Press enter to retry...")
                        
                else:
                    input("Invalid format. Press enter to retry...")
            else:
                input("Invalid format. Press enter to retry...")


        if no==5:
            append=[str(len(att)),stud,name,statu,date,time+"\n"]
            appstr="|".join(append)
            f.write(appstr)
            f.close()
            input("Data added successfully. Press enter to return to attendance maintainance menu.")
            p=os.path.abspath("AttendanceFile")
            Main.student(p)
            no=99


        if no==99:
            loop=False
            


def delete(att,row,txtpath):
    f=open(txtpath,"w")
    row=int(row)
    att.pop(row)
    back=att.pop(0)
    newatt=[]
    newatt.append(back)
    no=1
    attstr=""
    for line in att:
        linelst=line.split("|")
        linelst.pop(0)
        linelst.insert(0,str(no))
        linestr="|".join(linelst)
        newatt.append(linestr)
        no+=1
    atttxt="".join(newatt)
    f.write(atttxt)
    f.close()
    input("Data deleted. Press enter to continue attendance maintenance.")
    p=os.path.abspath("AttendanceFile")
    Main.student(p)
    
            
            
def edit(txt,stud,status,att):
    f=open(txt,"w")
    index=0
    for line in att:
        if line.find(stud)!=-1:
            idx=att.index(line)
            index+=idx
        else:
            pass
        
    target=att.pop(index)
    targetlst=target.split("|")
    targetlst[3]=status
    targettxt="|".join(targetlst)
    att.insert(index,targettxt)
    atttxt="".join(att)
    f.write(atttxt)
    f.close()
    input("Data edited. Press enter to continue attendance maintenance.")




def attendance(attendance):
    path=os.path.abspath("Reports")
    file="Attendance Report.txt"
    path2=os.path.join(path,file)
    f=open(path2,"w")
    f.write(attendance)
    f.close()


        
    
    
    
def studadd(code,p):
    os.system("cls")
    print("-"*60)
    print("Attendance Adding System")
    print("-"*60)
    
    no=1
    loop=True
    while loop:
        if no==1:
            sub=input("Enter Course Code to Sign-in".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            if sub in courseid:
                no+=1
            elif sub=="Q":
                no=99
            elif sub=="B":
                no=1
            else:
                input("Invalid Course Code. Press enter to retry...")


        if no==2:
            week=input("Enter week of the course to Sign-in".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            path=os.path.join(p,sub)
            limit=len(os.listdir(path))
            weeklst=["%s"%x for x in range(1,limit+1)]
            if week in weeklst:
                lst=[sub,"_",str(week),".txt"]
                lsttxt="".join(lst)
                atttxt=os.path.join(path,lsttxt)
                f=open(atttxt,"r+")
                att=f.readlines()
                attstr="".join(att)
                line1=att[1].split("|")[4]
                date=line1
                if attstr.find(code)!=-1:
                    input("Attendace exists. Maybe wrong week is entered?")
                else:
                    no+=1
            elif week=="B":
                no-=1
            elif week=="Q":
                no=99
            else:
                input("Invalid week entered. Press enter to retry...")

            
        if no==3:
            stud=code
            print("Enter Student ID (Only numbers)".ljust(50)+"<B>ack <Q>uit to stop: %s"%stud)
            no+=1


    
        if no==4:
            name=input("Enter Name".ljust(50)+"<B>ack <Q>uit to stop: ")
            if name.upper()=="Q":
                no=99
            elif name.upper()=="B":
                no-=1
            else:
                checklst=[]
                numbers=["%s"%x for x in list(range(1,10))]
                for check in numbers:
                    if name.find(check)!=-1:
                        checklst.append(1)
                    else:
                        pass
                if sum(checklst)==0:
                    no+=1
                else:
                    input("Invalid name entered. Press enter to retry...")


        if no==5:
            weekpath=[sub,"_1.txt"]
            weeks="".join(weekpath)
            txt=os.path.join(path,weeks)
            f0=open(txt,"r")
            att0=f0.readlines()
            f0.close()
            timecheck=att0[0].split("|")[-2]
            time=input("Enter Student Sign-In Time (XX:XX:XX AM/PM)".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            if time.upper()=="Q":
                no=99
            elif time.upper()=="B":
                no-=1
            elif len(time)==11 or len(time)==10:
                timelst=list(range(1,6))+list(range(8,13))
                amlst=list(range(8,12))
                pmlst=list(range(1,6))+list(range(12,13))
                if time.count(":")==2 and time[:2].isdigit() and time[3:5].isdigit() \
                   and time[6:8].isdigit() and  time[-2:] in ["AM","PM"]:
                    if int(time[:2]) in timelst:
                        if int(time[:2]) in amlst and time[-2:]=="PM" or \
                           int(time[:2]) in pmlst and time[-2:]=="AM":
                            input("Invalid time1. Press enter to retry...")
                        else:
                            timecheck1=timecheck.split(":")
                            if timecheck1[-1][-2:]=="AM":
                                hour0=int(timecheck1[0])
                                mins0=int(timecheck1[1])
                            else:
                                hour0=int(timecheck1[0])+12
                                mins0=int(timecheck1[1])
                                
                            time.split(":")
                            if time[-2:]=="AM":
                                hour=int(time[:2])
                                mins=int(time[3:5])
                                secs=int(time[6:8])
                            else:
                                hour=int(time[:2])+12
                                mins=int(time[3:5])
                                secs=int(time[6:8])
                                
                            total0=hour0*60*60+mins0*60
                            total=hour*60*60+mins*60+secs
                            late=total-total0
                            
                            halfhour=30*60
                            half=(int(att0[0].strip("\n")[-1])/2)*60*60
                            if late>half:
                                statu="Absent"
                            elif late>halfhour:
                                statu="Late"
                            else:
                                statu="Joined"

                            no+=1
                    else:
                        input("Invalid time. Press enter to retry...")
                        
                else:
                    input("Invalid format. Press enter to retry...")
            else:
                input("Invalid format. Press enter to retry...")


        if no==6:
            append=[str(len(att)),stud,name,statu,date,time+"\n"]
            appstr="|".join(append)
            f.write(appstr)
            f.close()
            input("Data added successfully. Press enter to return to attendance maintainance menu.")
            p=os.path.abspath("AttendanceFile")
            Main.student(p)
            no=99


        if no==99:
            loop=False



    












