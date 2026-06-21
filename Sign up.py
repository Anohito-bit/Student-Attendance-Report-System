import os
import sys
import Record
path=os.path.abspath("Database")
sys.path.append(path)


def Database():
    loop=True
    while loop:
        os.system("cls")
        print("Sign-up interface")
        print("-"*100)
        role=input("<T>eacher / <S>tudent / <Q>uit\n").upper()
        if role=="T":
            Teacher()
            loop=False
        elif role=="S":
            Student()
            loop=False
        elif role=="Q":
            loop=False
        else:
            input("Invalid option. Press enter to retry...")



def Teacher():
    step=1
    lop=True
    while lop:
        if step==1:
            os.system("cls")
            Pass=input("Set your code (Please remember your code as it's for \
attendance checking.) <Q>uit\n")
            if Pass.upper()=="Q":
                lop=False
                Database()
            elif Pass=="":
                input("Invalid option. Press enter to try again...")
            else:
                step+=1

        if step==2:
            Ttxt=os.path.join(path,"Teacher.txt")
            Stxt=os.path.join(path,"Student.txt")
            Tf=open(Ttxt,"r")
            Sf=open(Stxt,"r")
            Tchecks=Tf.readlines()
            Schecks=Sf.readlines()
            Tf.close()
            Sf.close()
            
                
            if Tchecks.count(Pass+"\n")!=0:
                input("This code has been used. Try another code.")
                step=1
            else:
                if Schecks.count(Pass+"\n")!=0:
                    input("This code has been used. Try another code.")
                    step=1
                else:
                    step+=1
        
        if step==3:
            f=open(Ttxt,"r")
            lst=f.readlines()
            lst2=[]
            for line in lst:
                lst2.append(line)
            new=[Pass,"\n"]
            new2="".join(new)
            lst2.append(new2)
            f.close()
            tlst=""
            for line in lst2:
                tlst+=line
                Record.write(Ttxt,tlst)
            input("Code recorded. Press Enter to return to Sign-in interface ")
            lop=False
            Database()
                


           

def Student():
    step=1
    lop=True
    while lop:
        if step==1:
            os.system("cls")
            Pass=input("Set your code (Please remember your code as it's for \
attendance checking.) <Q>uit\n")
            if Pass.upper()=="Q":
                lop=False
                Database()
            elif Pass=="":
                input("Invalid option. Press enter to try again...")
            else:
                step+=1

        if step==2:
            Ttxt=os.path.join(path,"Teacher.txt")
            Stxt=os.path.join(path,"Student.txt")
            Tf=open(Ttxt,"r")
            Sf=open(Stxt,"r")
            Tchecks=Tf.readlines()
            Schecks=Sf.readlines()
            Tf.close()
            Sf.close()
            
                
            if Tchecks.count(Pass+"\n")!=0:
                input("This code has been used. Try another code.")
                step=1
            else:
                if Schecks.count(Pass+"\n")!=0:
                    input("This code has been used. Try another code.")
                    step=1
                else:
                    step+=1

        if step==3:
            f=open(Stxt,"r")
            lst=f.readlines()
            lst2=[]
            for line in lst:
                lst2.append(line)
            new=[Pass,"\n"]
            new2="".join(new)
            lst2.append(new2)
            f.close()
            tlst=""
            for line in lst2:
                tlst+=line
                Record.write(Stxt,tlst)
            input("Code recorded. Press Enter to return to Sign-in interface ")
            lop=False
            Database()
                
            
                    

        

    
Database()
