class Parent:
    bank_name='sbi'
    bank_ifsc='sbi2420'
    bank_roi=6
    def __init__(self,cn,ca,cb):
        self.cname=cn
        self.caccount=ca
        self.cbalance=cb
    @staticmethod
    def get_int_value():
        n=int(input())
        return n
    def withdar(self):
        amount=self.get_int_value()
        if self.cbalance>=amount:
            self.cbalance-=amount
            print('withdraw successfully')
        else:
            print('invalid amount')
        print('available balance:',self.cbalance)

    def deposit(self):
        amount=self.get_int_value()
        self.cbalance+=amount
        print('deposit successfully')

    def customer_details(self):
        print('customer name:',self.cname)
        print('customer account:',self.caccount)
        print('customer balance:',self.cbalance)

    def bank_details(cls):
        print('bank name:',bank_name)
        print('bank ifcs:',bank_ifsc)
        print('bank roi:',bank_roi)

    @classmethod
    def modify_roi(cls):
        new_roi=cls.get_int_value()
        bank_roi=new_roi
        print('new bank roi:',bank_roi)

    @staticmethod
    def get_str_value():
        st=input()
        return st

    @classmethod
    def change_ifsc(cls):
        new_ifsc=cls.get_str_value()
        bank_ifsc=new_ifsc
        print('bank new ifsc code is :',bank.ifsc)
'''
vinoth=Bank('P Vinoth',24202216,242016)
loki=Bank('S Lokesh',15022005,1502200511)
vinoth.customer_details()
loki.customer_details()
vinoth.withdar()
loki.withdar()
vinoth.deposit()
loki.deposit()
Bank.bank_details()
Bank.modify_roi()'''

class Child(Parent):
    
    
