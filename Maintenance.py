import os
import sys
p=os.path.abspath("AttendanceFile")
sys.path.append(p)
import Attendance as AT


spath=os.path.abspath("StudentCourses")
sys.path.append(spath)
spath1=os.path.join(spath,"Student.txt")
spath2=os.path.join(spath,"Courses.txt")
f=open(spath2,"r")
cosr=f.readlines()
f.close()
courseid=cosr[0].strip("\n").split(",")
courses =cosr[1].strip("\n").split(",")





def attgen():
    step=1
    loop=True
    while loop:
        if step==1:
            os.system("cls")
            print("-"*100)
            print("Student Attend File Maintenance")
            print("-"*100)
            sub=input("Course Code (XXXX1111)".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            if len(sub)==8:
                alpha=sub[:4]
                digit=sub[-4:]
                if alpha.isdigit() or not digit.isdigit():
                    input("Invalid option. Press any key to retry...")
                else:
                    path=os.path.abspath("AttendanceFile")
                    sys.path.append(path)
                    filelst=os.listdir(path)
                    if not sub in filelst:
                        input("Invalid course entered. Press enter to retry...")
                    else:
                        step+=1
            elif sub=="Q":
                step=99
            elif sub=="B":
                step=1
            else:
                input("Invalid option. Press enter to retry...")

                    
        if step==2:
            os.system("cls")
            print("-"*100)
            print("Student Attend File Maintenance")
            print("-"*100)
            print("Course Code (XXXX1111)".ljust(50)+"<B>ack <Q>uit to stop: %s"%sub)
            lpt=input("Session Code (L#/P#/T#)".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            longlpts=["Lecture","Practical","Tutorial"]
            lpts=["L","P","T"]
            if lpt=="Q":
                step=99
            elif lpt=="B":
                step-=1
            elif lpt in lpts:
                idx=lpts.index(lpt)
                longlpt=longlpts[idx]
                path1=os.path.join(path,sub)
                subweek=[sub,"_1.txt"]
                subweeks="".join(subweek)
                path2=os.path.join(path1,subweeks)
                f=open(path2,"r")
                lines=f.readlines()
                f.close()
                line1=lines[0]
                if line1.find(longlpt)!=-1: 
                    if lpt=="L":
                        clas="Lecture"
                    if lpt=="P":
                        clas="Practical"
                    if lpt=="T":
                        clas="Tutorial"
                    step+=1
                else:
                    loonglpt=line1.split("|")[-3].strip("\n")
                    input("Invalid course type. Maybe you mean %s?"%loonglpt)
                
            else:
                input("Invalid option. Press enter to retry")


        if step==3:
            os.system("cls")
            print("-"*100)
            print("Student Attend File Maintenance")
            print("-"*100)
            print("Course Code (XXXX1111)".ljust(50)+"<B>ack <Q>uit to stop: %s"%sub)
            print("Session Code (L#/P#/T#)".ljust(50)+"<B>ack <Q>uit to stop: %s"%lpt)
            limit=len(os.listdir(path1))
            week=input(("Week Number (01-%s)"%str(limit)).ljust(50)+"<B>ack <Q>uit to stop: ")
            if week.isdigit() and int(week) in list(range(1,limit+2)):
                step+=1
            elif week.upper()=="Q":
                step=99
            elif week.upper()=="B":
                step-=1
            elif week.isdigit() and int(week)>limit+1:
                input("You can only create a new attendance of the next continuous week after the last week.(Week %d)"%(limit+1))
            else:
                input("Invalid week. Press enter to retry...")


        if step==4:
            global date
            os.system("cls")
            print("-"*100)
            print("Student Attend File Maintenance")
            print("-"*100)
            print("Course Code (XXXX1111)".ljust(50)+"<B>ack <Q>uit to stop: %s"%sub)
            print("Session Code (L#/P#/T#)".ljust(50)+"<B>ack <Q>uit to stop: %s"%lpt)
            print(("Week Number (01-%s)"%str(limit)).ljust(50)+"<B>ack <Q>uit to stop: %s"%week)
            date=input("Session date (DD-MM-YYYY)".ljust(50)+"<B>ack <Q>uit to stop: ")
            if len(date)==10:
                if int(week) in list(range(1,limit+1)):
                    weektxt=[sub,"_",week,".txt"]
                    weektxt2="".join(weektxt)
                    path3=os.path.join(path1,weektxt2)
                    f=open(path3,"r")
                    datecheck=f.readlines()
                    datecheck2=datecheck[1]
                    datecheck3=datecheck2.split("|")
                    f.close()
                    if date in datecheck3:
                        step+=1
                    else:
                        date2=datecheck3[4]
                        input("Invalid date entered. Maybe you mean %s?"%date2)
                else:
                    if int(week)==limit+1:
                        if date[:2].isdigit() and date[3:5].isdigit() and date[-4:].isdigit()\
                           and date.count("-")==2:
                            step+=1
                        else:
                            input("Invalid date format. Press enter to retry...")
                                
                    
                    
            elif date.upper()=="Q":
                step=99
            elif date.upper()=="B":
                step-=1
            else:
                input("Invalid format. Press enter to retry...")

                
        if step==5:
            os.system("cls")
            print("-"*100)
            print("Student Attend File Maintenance")
            print("-"*100)
            print("Course Code (XXXX1111)".ljust(50)+"<B>ack <Q>uit to stop: %s"%sub)
            print("Session Code (L#/P#/T#)".ljust(50)+"<B>ack <Q>uit to stop: %s"%lpt)
            print(("Week Number (01-%s)"%str(limit)).ljust(50)+"<B>ack <Q>uit to stop: %s"%week)
            print("Session date (DD-MM-YYYY)".ljust(50)+"<B>ack <Q>uit to stop: %s"%date)
            time=input("Session Time (08:00:00 AM to 05:30:00 PM)".ljust(50)+"<B>ack <Q>uit to stop: ").upper()
            if len(time)==11 or len(time)==10:
                path1=os.path.join(path,sub)
                subweek=[sub,"_1.txt"]
                subweeks="".join(subweek)
                path2=os.path.join(path1,subweeks)
                f=open(path2,"r")
                lines=f.readlines()
                line0=lines[0]
                line=line0.split("|")
                timecheck=line[-2]
                if int(week) in list(range(1,limit+1)):
                    if time[:8]==timecheck[:8] and time[-2:]==timecheck[-2:]:
                        hour=time[:2]
                        mins=time[3:5]
                        step+=1
                        print()
                    else:
                        input("Invalid time session. Maybe you mean %s?"%timecheck)
                else:
                    if int(week)==limit+1:
                        timelst=list(range(1,6))+list(range(8,13))
                        amlst=list(range(8,12))
                        pmlst=list(range(1,6))+list(range(12,13))
                        if time.count(":")==2 and time[:2].isdigit() and time[3:5].isdigit() \
                           and time[6:8].isdigit() and  time[-2:] in ["AM","PM"]:
                            if int(time[:2]) in timelst:
                                if int(time[:2]) in amlst and time[-2:]=="PM" or \
                                   int(time[:2]) in pmlst and time[-2:]=="AM":
                                    input("Invalid time. Press enter to retry...")
                                else:
                                    step+=1
                        else:
                            input("Invalid time. Press enter to retry...")
            elif time=="Q":
                step=99
            elif time=="B":
                step-=1
            else:
                input("Invalid format. Press enter to retry...")
                

        if step==6:
            lop=True
            while lop:
                os.system("cls")
                print("-"*100)
                print("Student Attend File Maintenance")
                print("-"*100)
                print("Course Code (XXXX1111)".ljust(50)+"<B>ack <Q>uit to stop: %s"%sub)
                print("Session Code (L#/P#/T#)".ljust(50)+"<B>ack <Q>uit to stop: %s"%lpt)
                print(("Week Number (01-%s)"%str(limit)).ljust(50)+"<B>ack <Q>uit to stop: %s"%week)
                print("Session date (DD-MM-YYYY)".ljust(50)+"<B>ack <Q>uit to stop: %s"%date)
                print("Session Time (08:00:00 AM to 05:30:00 PM)".ljust(50)+"<B>ack <Q>uit to stop: %s"%time)
                opt=input("<G>enerate New File | <R>eset Data | <Q>uit\n").upper()
                if opt=="G":
                    path=os.path.abspath("AttendanceFile")
                    sys.path.append(path)
                    path2=os.path.join(path,sub)
                    sys.path.append(path2)
                    check=[sub,"_",str(int(week))]
                    check2="".join(check)
                    Available=os.listdir(path2)
                    week1lst=[sub,"_1.txt"]
                    week1="".join(week1lst)
                    path3=os.path.join(path2,week1)
                    f=open(path3,"r")
                    line0=f.readlines()[0]
                    linelst=line0.split("|")
                    value=linelst[-1]
                    import Attendance as AT
                    if Available.count(check2+".txt")!=0:
                        lop=False
                        step+=1
                        statu="exists."
                    else:
                        txtpath1=[check2,".txt"]
                        txtpath2="".join(txtpath1)
                        txt=os.path.join(path2,txtpath2)
                        AT.gen(txt,clas,time,value)
                        lop=False
                        step+=1
                        statu="generated."

                elif opt=="R":
                    lop=False
                    step=1
                    print()
                    
                elif opt=="Q":
                    lop=False
                    loop=False
                    step=99
                    
                else:
                    input("Invalid option. Press any key to retry...")

                    
        if step==7:
            lop=True
            while lop:
                os.system("cls")
                print()
                print("Course Code".ljust(50)+"<Q>uit to stop: %s"%sub)
                print("Session Code (L#/P#/T#)".ljust(50)+"<Q>uit to stop: %s"%lpt)
                print("Week Number (01-12)".ljust(50)+"<Q>uit to stop: %.2d"%int(week))
                print("Session date (DD-MM-YYYY)".ljust(50)+"<Q>uit to stop: %s"%date)
                print("Session Time (08:00:00 AM to 05:30:00 PM)".ljust(50)+"<Q>uit to stop: %s"%time)
                print()
                opt=input("File %s \n<M>aiatain File | <R>eset Data | <Q>uit\n"%statu).upper()
                if opt=="G":
                    path=os.path.abspath("AttendanceFile")
                    sys.path.append(path)
                    path2=os.path.join(path,sub)
                    sys.path.append(path2)
                    check=[sub,"_",str(int(week))]
                    check2="".join(check)
                    Available=os.listdir(path2)
                    import Attendance as AT
                    if Available.count(check2)!=0:
                        step=7
                    else:
                        txtpath1=[check2,".txt"]
                        txtpath2="".join(txtpath1)
                        txt=os.path.join(path2,txtpath2)
                        AT.gen(txt,clas)
                        step=7
                            
                elif opt=="R":
                    lop=False
                    step=1
                    print()

                elif opt=="M":
                    attmain(sub,week)
                    lop=False
                    loop=False
                
                elif opt=="Q":
                    lop=False
                    loop=False
                    step=99
                    
                else:
                    input("Invalid option. Press any key to retry...")

            
            
            
        if step==99:
            loop=False
    

        

        
def attmain(sub,week):
    path=os.path.abspath("AttendanceFile")
    sys.path.append(path)
    attpath=os.path.join(path,sub)
    sys.path.append(attpath)
    available=os.listdir(attpath)
    limit=len(available)    
    loop=True
    while loop:
            os.system("cls")
            txt1=[sub,"_",str(week),".txt"]
            txt2="".join(txt1)
            txtpath=os.path.join(attpath,txt2)
            f=open(txtpath,"r")
            att=f.readlines()
            f.close()
            cos=courses[courseid.index(sub)]
            print("-"*100)
            print(sub,"(",cos,")","(Week %s)"%str(week),sep="")
            print("-"*100)
            print("UTAR CFS Course Students Attendance Maintenance")
            print("-"*100)
            for line in att:
                if len(line)==0:
                    pass
                else:
                    line2=line.strip("\n").split("|")
                    l0=line2[0]
                    l1=line2[1]
                    l2=line2[2]
                    l3=line2[3]
                    l4=line2[4]
                    l5=line2[5]
                    print(l0.ljust(4)+l1.ljust(9)+l2.ljust(50)+l3.ljust(11)+l4.ljust(12)+l5.ljust(11))
            print()
            print()
            print("<A>dd <D>elete <E>dit        <Q>uit")
            print("-"*100)
            lop=True
            while lop:
                opt=input("Option >> ").upper()
                if opt=="A":
                    print()
                    AT.add(attpath,sub,txtpath,date)
                    lop=False
                elif opt=="D":
                    lop=False
                    lp=True
                    while lp:
                        row=input("Select the row to delete >> ")
                        if row.isdigit():
                            if int(row) in list(range(1,len(att))):
                                f=open(txtpath,"r+")
                                att=f.readlines()
                                f.seek(0)
                                f.write("")
                                AT.delete(att,row,txtpath)
                                lp=False
                        else:
                            input("Invalid row. Press enter to retry...")
                elif opt=="E":
                    f=open(txtpath,"r")
                    att=f.readlines()
                    atttxt="".join(att)
                    f.close()
                    lop=False
                    lp=True
                    no=1
                    while lp:
                        if no==1:
                            stud=input("Enter the Student ID of that wanted to be edit".ljust(70)\
                                       +"<B>ack <Q>uit : ")
                            if len(stud)==7 and stud.isdigit():
                                if atttxt.find(stud)!=-1:
                                    no+=1
                                else:
                                    input("Student not found. Press enter to retry...")
                            elif stud.upper()=="Q":
                                no=99
                            elif stud.upper()=="B":
                                no=1
                            else:
                                input("Invalid Student ID entered. Press enter to retry...")

                                
                        if no==2:
                            statlst=["ABSENT","MC","LATE","JOINED"]
                            status=input("Enter the status that wanted to be edit \
(Joined/Late/Absent/MC)".ljust(70)+"<B>ack <Q>uit : ")
                            if status.isalpha() and status.upper() in statlst:
                                no+=1
                            elif status.upper()=="Q":
                                no=99
                            elif status.upper()=="B":
                                no-=1
                            else:
                                input("Invalid status entered. Press enter to retry...")

                        if no==3:
                            f=open(txtpath,"w")
                            f.write("")
                            f.close()
                            AT.edit(txtpath,stud,status,att)
                            lp=False

                        if no==99:
                            lp=False
                                                        
                            
                elif opt=="Q":
                    lop=False
                    loop=False
                else:
                    input("Invalid option. Press enter to retry...")
                    print()



            
            
            
def smain(spath,courseid,path):
    sys.path.append(spath)
    spath1=os.path.join(spath,"Student.txt")
    spath2=os.path.join(spath,"Courses.txt")
    no=0
    loop=True
    while loop:
        if no==0:
            os.system("cls")
            print("-"*60)
            print("System Maintenance")
            print("-"*60)
            print("1. Courses Edit")
            print()
            sel=input("Option  <Q>uit: ")
            if sel=="1":
                no=1
            elif sel.upper()=="Q":
                no=99
            else:
                input("Invalid option entered. Press enter to retry...")

        if no==1:
            os.system("cls")
            print("-"*60)
            print("Courses Edit Interface")
            print("-"*60)
            edit=input("Enter course code of course that need edit".ljust(50)+"<Q>uit : ").upper()
            if edit in courseid:
                idx=courseid.index(edit)
                lop=True
                while lop:
                    os.system("cls")
                    print("Enter course code of course that need edit".ljust(50)+"<Q>uit : %s"%edit)
                    change=input("Enter new course name".ljust(50)+"<Q>uit : ").upper()
                    check=""
                    error=0
                    for a in change:
                        if a==" ":
                            pass
                        elif a.isalpha():
                            check+=a
                        else:
                            error+=1
                    if check.isalpha() and error==0:
                        courses[idx]=change
                        f=open(spath2,"w")
                        coursestxt=",".join(courses)+"\n"
                        courseidtxt=",".join(courseid)+"\n"
                        writelst=[courseidtxt,coursestxt]
                        write="".join(writelst)
                        f.write(write)
                        f.close()
                        input("Data edited. Press enter to back to system maintenance interface... ")
                        lop=False
                        no=0
            elif edit=="Q":
                no=99
            else:
                input("Invalid course code entered. Press enter to retry...")

        if no==99:
            loop=False

            

def student(path):
        cosi=[]
        student=[]
        for cos in courseid:
            cospath=os.path.join(path,cos)
            coss=os.listdir(cospath)
            cosi.append([cos])
            names=[]
            for week in coss:
                pathtxt=os.path.join(cospath,week)
                f=open(pathtxt,"r")
                att=f.readlines()
                f.close()
                for line in att:
                    linelst=line.split("|")
                    studid=linelst[1]
                    name=linelst[2]
                    check=[studid,name]
                    check2="-".join(check)
                    if names.count(check2)==0:
                        if names[:7]==check2[:7]:
                            pass
                        else:
                            appendlst=[studid,name]
                            append="-".join(appendlst)
                            names.append(append)
                    else:
                        pass
            student.append(names)
            
        f=open(spath1,"w")
        costudtxt=""
        for x in list(range(len(cosi))):
            costudlst=cosi[x]+student[x]
            costud="|".join(costudlst)+"\n"
            costudtxt+=costud
        f.write(costudtxt)
        f.close()

        
    

                




def report():
    loop=True
    while loop:
        os.system("cls")
        print("-"*60)
        print("Report")
        print("-"*60)
        print("1. Full Attendance Report")
        print("2. Bar List")
        print()         
        print("-"*60)
        f=open(spath1,"r")
        studentlst=f.readlines()
        f.close()
        coslsts=[]
        studidlst=[]
        values=[]
        standard=[]
        for cos in studentlst:
            coslst=cos.strip("\n").split("|")
            sub=coslst.pop(0)
            coslst.pop(0)
            path2=os.path.abspath("AttendanceFile")
            path=os.path.join(path2,sub)
            idlst=[]
            valuelsts=[0 for x in  range(len(coslst))]
            limit=len(os.listdir(path))
            valueweek=[sub,"_1.txt"]
            valueweeks="".join(valueweek)
            valuepath=os.path.join(path,valueweeks)
            f=open(valuepath,"r")
            valuelst=f.readlines()[0].strip("\n").split("|")
            f.close()
            value=int(valuelst[-1])
            coslsts.append([sub])
            totalhour=value*limit
            standard.append(totalhour)
            for stud in coslst:
                idname=stud.split("-")
                ids=idname[0]
                idlst.append(ids)
            for ids in idlst:
                idx=idlst.index(ids)
                for no in range(1,limit+1):
                    week=[sub,"_",str(no),".txt"]
                    weeks="".join(week)
                    txt=os.path.join(path,weeks)
                    f=open(txt,"r")
                    att=f.readlines()
                    f.close()
                    att.pop(0)
                    for line in att:
                        if line.find(ids)!=-1:
                            line2=line.split("|")
                            status=line2[3]
                            if status.upper() in ["MC","JOINED","LATE"]:
                                valuelsts[idx]+=value
            studidlst.append(idlst)
            values.append(valuelsts)
        
        attratelst=[]
        for x in range(len(coslsts)):
            stud=studidlst[x]
            cosattrate=[]
            for y in range(len(stud)):
                attrate=(values[x][y]/standard[x])*100
                rate="%.2f"%attrate+"%"
                cosattrate.append(str(rate))
            attratelst.append(cosattrate)

        attendances=[]
        for x in range(len(studidlst)):
            stud=studidlst[x]
            attendancelst=[]
            for y in range(len(stud)):
                attendance2=[studidlst[x][y],attratelst[x][y]]
                attendance=":".join(attendance2)
                attendancelst.append(attendance)
            attendances.append(attendancelst)
        

        fullattstr=""
        for x in range(len(coslsts)):
            attendance=attendances[x]
            fullatt2=coslsts[x]+attendance
            fullatt="|".join(fullatt2)+"\n"
            fullattstr+=fullatt
                
        AT.attendance(fullattstr)

        path2=os.path.abspath("Reports")
        path=os.path.join(path2,"Attendance Report.txt")
        f=open(path,"r")
        att=f.readlines()
        newatt=[]
        f.close()
        for line in att:
            line2=line.strip("\n")
            newatt.append(line2)

        subatt=[]
        for subject in courseid:
            for line in newatt:
                if line.find(subject)!=-1:
                    subatt.append(line)

        #Write reports
        fullatt=[]
        baratt=[]
        for line in att:
            full=[]
            bar=[]
            attlst=line.split("|")
            cos=attlst.pop(0)
            full.append(cos)
            bar.append(cos)
            for at in attlst:
                rates=at.strip("\n").split(":")
                rate=rates[1].strip("%")
                if at.find("100.00%")!=-1:
                    full.append(at)
                elif float(rate)<80:
                    bar.append(at)
                else:
                    pass
            fulls="|".join(full)
            bars ="|".join(bar)
            fullatt.append(fulls)
            baratt.append(bars)
            
        fullwrite="\n".join(fullatt)
        barwrite="\n".join(baratt)
        fullpath=os.path.join(path2,"Full Attendance Report.txt")
        barpath =os.path.join(path2,"Bar List.txt")
        ff=open(fullpath,"w")
        bf=open(barpath,"w")
        ff.write(fullwrite)
        bf.write(barwrite)
                    
            
            
            
                    
        opt=input("Option  <Q>uit: ")
        if opt.upper()=="Q":
            loop=False
        elif opt in ["%s"%x for x in range(1,5)]:
            lop=True
            while lop:
                print()
                os.system("cls")
                print("-"*60)
                print("Report")
                print("-"*60)
                cosid=input("Enter course code".ljust(40)+"<Q>uit: ").upper()
                if len(cosid)==8 and cosid in courseid:
                    cos=cosid
                    no=1
                elif cosid=="Q":
                    no=99
                else:
                    input("Invalid option entered. Press enter to retry...")
                    
                if no==1:
                    print()
                    if opt=="1":#full
                        idx=0
                        for sub in subatt:
                            if sub.find(cos)!=-1:
                                idx+=subatt.index(sub)
                        fullatt=subatt[idx].split("|")
                        sub=fullatt.pop(0)
                        os.system("cls")
                        print("-"*60)
                        print("Full Attendance Report",sub,courses[courseid.index(sub)],sep="|")
                        print("-"*60)
                        full=[]
                        for att in fullatt:
                            if att.find("100.00%")!=-1:
                                full.append(att)
                            else:
                                pass
                        fullatttxt="\n".join(full)
                        print(fullatttxt)
                        print()
                        input("Press enter to back to reports interface.")
                          
                        
                    if opt=="2":#bar
                        idx=0
                        for sub in subatt:
                            if sub.find(cos)!=-1:
                                idx+=subatt.index(sub)
                        fullatt=subatt[idx].split("|")
                        sub=fullatt.pop(0)
                        os.system("cls")
                        print("-"*60)
                        print("Bar List",sub,courses[courseid.index(sub)],sep="|")
                        print("-"*60)
                        bar=[]
                        for att in fullatt:
                            rate=att.split(":")
                            attrate=rate[1]
                            if float(attrate.strip("%"))<80:
                                bar.append(att)
                            else:
                                pass
                        baratttxt="\n".join(bar)
                        if len(bar)==0:
                            print("No record found.")
                        else:
                            print(baratttxt)
                        print()
                        input("Press enter to back to reports interface.")

                if no==99:
                    lop=False

        else:
            input("Invalid option. Press enter to retry...")
                
            
                
            
        

        
            
                            
                

            
       
    













        
    




























    

