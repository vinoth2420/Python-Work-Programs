class School:
    school_name='csi goodlet hr sec school'
    school_addres='sholingur'
    school_district='thiruvallur'

    def __init__(self,sn,sc,sm,sd,sg,sa):
        self.sname=sn
        self.sclass=sc
        self.smobile=sm
        self.saddres=sd
        self.sgender=sg
        self.sage=sa

    def Student_info(self):
        print('student name is :',self.sname)
        print('student name is :',self.sclass)
        print('student name is :',self.smobile)
        print('student name is :',self.saddres)
        print('student name is :',self.sgender)
        print('student name is :',self.sage)

    def Update_class(self):
        new_class=input('enter new class:')
        self.sclass=new_class
        print('new class of the student :',self.sclass)

    def Update_age(self):
        new_age=int(input('enter new age:'))
        self.sage=new_age
        print('new age of the student :',self.sage)

vinoth=School('P Vinoth','first year',9790252049,'periyaramapuram','male',22)
vinoth.Student_info()
vinoth.Update_class()
vinoth.Update_age()
