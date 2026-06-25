from abc import ABC,abstractmethod
from pathlib import Path
import json

data={"students":[],"teachers":[]}

class person(ABC):
    
    def __init__(self,name,idn,age,email):
        self.name=name
        self.idn=idn
        self.age=age
        self.email=email

    @staticmethod 
    def check_email(email):
        if not '@' in email or '.com' not in email:
            raise ValueError('Invalid Email')
        return True
        
    @abstractmethod
    def dict(self):
        self.check_email(self.email)
        return{
            "Name":self.name,
            "ID":self.idn,
            "Age":self.age,
            "E-mail Adress":self.email
        }

class students(person):
    def __init__(self,name,idn,age,email,cla,grades=None,fees=None):
        super().__init__(name,idn,age,email)
        self.cla=cla
        self.grades= grades if grades is not None else {}
        self.fees= fees if fees is not None else {"January": "Not Paid","February": "Not Paid","March": "Not Paid","April": "Not Paid","May": "Not Paid","June": "Not Paid","July": "Not Paid","August": "Not Paid","September": "Not Paid","October": "Not Paid","November": "Not Paid","December": "Not Paid"}

    def dict(self):
        for student in data['students']:
            if student['ID'] == self.idn:
                student['Name'] = self.name
                student['Age'] = self.age
                student['E-mail Adress'] = self.email
                student['Class'] = self.cla
                student['Grades'] = self.grades
                student['Fees paid'] = self.fees
                return
        
        dic=super().dict()
        dic['Class']=self.cla
        dic["Grades"]=self.grades
        dic["Fees paid"]=self.fees
        data['students'].append(dic)

    def add_grade(self,sub,g):
        for i in data['students']:
            if self.idn==i['ID']:
                i['Grades'][sub]=g
                mng.save()
                break
        else:
            print("Student not found")

    def del_grades(self,sub):
       for i in data['students']:
            if self.idn==i['ID']:
                if sub in i['Grades']:
                    del i['Grades'][sub]
                    mng.save()
                else:
                    print("Subject is not registered")

    def update_fees(self,mon,amt):
       for i in data['students']:
            if self.idn==i['ID']:
                if mon in i['Fees paid']:
                    if i['Fees paid'][mon]=="Not Paid":
                        i['Fees paid'][mon]=amt
                        mng.save()
                        break
                    else:
                        print("Fees Already Paid")
                else:
                    print("Invalid Input")

    def dlt_students(self,idn):
         for i in data['students']:
            if i['ID']==idn:
                data['students'].remove(i)
    
class teachers(person):
    def __init__(self,name,idn,age,email,tech=None,sal=None):
        super().__init__(name,idn,age,email)
        self.tech=  tech if tech is not None else {}
        self.sal= sal if sal is not None else {"January": "Not Paid","February": "Not Paid","March": "Not Paid","April": "Not Paid","May": "Not Paid","June": "Not Paid","July": "Not Paid","August": "Not Paid","September": "Not Paid","October": "Not Paid","November": "Not Paid","December": "Not Paid"}

    def dict(self):
        dic=super().dict()
        dic["teaches"]=self.tech
        dic["salary paid"]=self.sal
        data['teachers'].append(dic)

    def add_tech(self,subj,cll):
        for i in data['teachers']:
            if self.idn==i['ID']:
                if subj in i['teaches']:
                    if cll in i['teaches'][subj]:
                        print("Already Updated")
                    else: 
                        i['teaches'][subj].append(cll)
                else:
                    i['teaches'][subj]=[cll]
                mng.save()
                return

    def del_tech(self,subj,cll):
        for i in data['teachers']:
            if self.idn==i['ID']:
                if subj in i['teaches']:
                    if cll in i['teaches'][subj]:
                        i['teaches'][subj].remove(cll)
                    else: 
                         print("The Information Entered is Wrong")
                else:
                   print("The Information Entered is Wrong")
                mng.save()
                return

    def add_salary(self,mon,amt):
        for i in data['teachers']:
            if self.idn==i['ID']:
                if mon in i['salary paid']:
                    if i['salary paid'][mon]=="Not Paid":
                        i['salary paid'][mon]=amt
                        mng.save()
                        break
                    else:
                        print("Salary Already Paid")
                else:
                    print("Invalid Input")

    def view_salary(self):
        for i in self.sal:
            print(f"{i}-{self.sal[i]}")
                
    def dlt_teachers(self,idn):
            for i in data['teachers']:
                if i['ID']==idn:
                    data['teachers'].remove(i)

class school_maneger:
    def __init__(self):
        self.file= Path("school_database.json")
        global data
        with open(self.file,'r') as f:
            data=json.load(f)

    def save(self):
        with open(self.file,'w') as f:
            json.dump(data,f,indent=4)

    def view_students(self,idd):
        d=data['students']
        for i in d:
            if i['ID']==idd:
                print(i)
                return
        else:
            print("Student not found")

    def view_teachers(self,idd):
        d=data['teachers']
        for i in d:
            if i['ID']==idd:
                print(i)
                return
        else:
            print("Teacher not found")

    

print("1.Students")
print("2.Teachers") 
mng = school_maneger()

def student_menu():
    print("1 to add Student-")
    print("2 to view Student details-")
    print("3 to Edit the Grades-")
    print("4 to Enter the fees")
    print("5 to Delete Students-")
    ch=int(input("Enter the choice-"))
    if ch==1:
        name=input("Enter the Name-")
        idn=input("Enter the Student id-")
        age=int(input("Enter the students age-"))
        cla=input("Enter the Class-")
        email=input("Enter the E-mail Address-")
        s=students(name,idn,age,email,cla)
        s.dict()
        mng.save()
    elif ch==2:
        idn=input("Enter the Student ID-")
        mng.view_students(idn)
    elif ch==3:
        mng.__init__()
        print("1 to Add Grades")
        print("2 to delete Grades")
        h=int(input("Enter Your Choice-"))
        if h==1:
            idd=input("Enter The students ID-")
            sub=input("Enter the subject-")
            g=int(input("Enter the grades-"))
            for i in data['students']:
                if idd==i['ID']:
                     s=students(i['Name'],i['ID'],i['Age'],i['E-mail Adress'],i['Class'])
                     s.add_grade(sub,g)
                     break
                else:
                    print("Student not found")
        elif h==2:
            idd=input("Enter The students ID-")
            sub=input("Enter the subject-")
            for i in data['students']:
                if idd==i['ID']:
                    s=students(i['Name'],i['ID'],i['Age'],i['E-mail Adress'],i['Class'])
                    s.del_grades(sub)
                    break
                else:
                    print("Student not found")
        else:
            print("Invalid Input")
    elif ch==4:
        idd=input("Enter the Student ID-")
        mon=input("Enter the month-")
        amt=int(input("Enter the amount Paid-"))
        for i in data['students']:
            if idd==i['ID']:
                 s=students(i['Name'],i['ID'],i['Age'],i['E-mail Adress'],i['Class'])
                 s.update_fees(mon,amt)
                 break
            else:
                print("Student not found")
    elif ch==5:
        idn=input("Enter the Student ID")
        mng.__init__()
        for i in data['students']:
            if i['ID']==idn:
                s=students(i['Name'],i['ID'],i['Age'],i['E-mail Adress'],i['Class'])
                s.dlt_students(i['ID'])
                mng.save()
    else:
            print("Invalid Input")

def teachers_menu():
    print("1 to add Teacher-")
    print("2 to view Teacher details-")
    print("3 to update Teaching Duty-")
    print("4 to update Salary")
    print("5 to delete a Teacher-")
    ch=int(input("Enter the choice-"))
    if ch==1:
        name=input("Enter the Name")
        idn=input("Enter the teacher ID")
        age=input("Enter the teachers Age")
        email=input("Enter the email")
        t=teachers(name,idn,age,email)
        t.dict()
        mng.save()
    elif ch==2:
        idd=input("Enter the Teachers ID-")
        mng.view_teachers(idd)
    elif ch==3:
        mng.__init__()
        print("1 to add Teaching Responsibility")
        print("2 to remove a Teaching Responsibility")
        h=int(input("Enter the choice-"))
        if h==1:
            idd=input("Enter The teacher ID-")
            subj=input("Enter the subject-")
            cll=int(input("Enter the classes-"))
            for i in data['teachers']:
                if idd==i['ID']:
                    t=teachers(i['Name'],i['ID'],i['Age'],i['E-mail Adress'])
                    t.add_tech(subj,cll)
                    break
                else:
                    print("Teacher Dosent Exists")
        elif h==2:
            idd=input("Enter The teacher ID-")
            subj=input("Enter the subject-")
            cll=int(input("Enter the classes-"))
            for i in data['teachers']:
                if idd==i['ID']:
                    t=teachers(i['Name'],i['ID'],i['Age'],i['E-mail Adress'])
                    t.del_tech(subj,cll)
                    break
                else:
                    print("Teacher Dosent Exists")
    elif ch==4:
        idd=input("Enter the Teachers ID")
        mon=input("Enter the month")
        amt=int(input("Enter the amount"))
        for i in data['teachers']:
                if idd==i['ID']:
                    t=teachers(i['Name'],i['ID'],i['Age'],i['E-mail Adress'])
                    t.add_salary(mon,amt)
                    break
                else:
                    print("Teacher Dosent Exists")
    elif ch==5:
        idn=input("Enter the Teacher ID")
        mng.__init__()
        for i in data['teachers']:
            if i['ID']==idn:
                t=teachers(i['Name'],i['ID'],i['Age'],i['E-mail Adress'])
                t.dlt_teachers(i['ID'])
                mng.save()
    else:
        print("Invalid Input")

c=int(input("Enter the choice-"))
if c==1:
    student_menu()
elif c==2:
   teachers_menu()
else:
    print("Invalid Input")

