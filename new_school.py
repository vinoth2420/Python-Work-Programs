class Address:
    def __init__(self,ct,cs,cc):
        self.scity=ct
        self.sstate=cs
        self.scountry=cc

    def display_address(self):
        print('address city:',self.scity)
        print('address state:',self.sstate)
        print('address country:',self.scountry)

class Student:
    def __init__(self,sn,sc,sa):
        self.sname=sn
        self.sclass=sc
        self.saddress=sa

    def display_student(self):
        print('student name:',self.sname)
        print('student class:',self.sclass)
        print('student address:')
        self.saddress.display_address()

Bangalore=Address('bangalore','karnataka','india')
'''Bangalore.display_address()'''
vinoth=Student('Vinoth','third year',Bangalore)
vinoth.display_student()
loki=Student('lokesh','third year',Bangalore)
loki.display_student()
