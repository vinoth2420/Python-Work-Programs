class Car:
    def __init__(self,cm,cc,cmi,cp):
        self.carmodal=cm
        self.carcolor=cc
        self.carmileage=cmi
        self.carprice=cp

    def display_car(self):
        print('car modal is :',self.carmodal)
        print('car color is :',self.carcolor)
        print('car maileage is :',self.carmileage)
        print('car price is :',self.carprice)

    def start(self):
        print('car start')

    def accelerate(self):
        print('car is in top speed:',self.carmileage)

    def stop(self):
        print('car is stop')


class Driver:
    def __init__(self,dn,de,di):
        self.drivername=dn
        self.driverexprience=de
        self.driverid=di
        cmo=input()
        cco=input()
        cmi=int(input())
        cpr=int(input())
        car=Car(cmo,cco,cmi,cpr)
        self.cardetails=car

    def display_driver(self):
        print('driver name is:',self.drivername)
        print('driver exorience is :',self.driverexprience)
        print('driver id is :',self.driverid)
        print('driver car details:')
        self.cardetails.display_car()

    def driver(self):
        self.cardetails.start()
        self.cardetails.accelerate()
        self.cardetails.stop()


vinoth=Driver('vinoth','5 years',2420)
'''vinoth.display_driver()'''
vinoth.driver()
