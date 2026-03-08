class Company:
    company_name='abc'
    company_location='Tamilnadu'
    company_employe=0
    def __init__(self,en,es,ej,ex):
        self.employename=en
        self.employesal=es
        self.employejob=ej
        Company.company_employe+=1

    def __del__(self):
        Company.company_employe-=1

