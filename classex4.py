class Rectangle:
    def __init__(self,rh,rw):
        self.rhight=rh
        self.rwight=rw
    def __lt__(self,second):
        area1=self.rhight*self.rwight
        area2=second.rhight*self.rwight
        return area1<area2        


r1=Rectangle(20,30)
r2=Rectangle(40,40)
r3=Rectangle(40,60)
print(r1<r2)



class Book:
    def __init__(self,bn,bp,ba):
        self.bname=bn
        self.bprice=bp
        self.bauthor=ba

    def __str__(self):
        return self.bname

    def __add__(self,second):
        print('add is called')
        return self.bprice+second.bprice
    def __sub__(self,second):
        print('sub is called')
        amount=self.bprice-second.bprice
        if amount>0:
            return f'shopkeeper has to give {amount}'
        elif amount<0:
            amount*=-1
            return f'shopkeeper will get {amount}'
        else:
            return 'no need of giving or taking money'

    def __mul__(self,vlaue):
        return self.bprice*value
    def __truediv__(self,value):
        return self.bprice/value

python=Book('python',10000,'GVR')
django=Book('django',20000,'ABC')
print(python+django)
print(python-django)
print(python*3)
print(python/2)
