import sqlite3

def connect():
    con=sqlite3.connect('hai.db')
    print('connection object is created')
    return con

conobject=connect()

def create_table(conobject):
    cur=conobject.cursor()
    cur.execute("create table employee(id integer, name text)")
    print("table is created successfully")
    conobject.commit()

#create_table(conobject)

def insert_data(conobject):
    cur=conobject.cursor()
    cur.execute("insert into employee(id, name) values (1, 'vinoth')")
    cur.execute("insert into employee(id, name) values (2, 'lokesh')")
    cur.execute("insert into employee(id, name) values (3, 'sibi')")
    print('values are inserted')
    conobject.commit()

#insert_data(conobject)

def fetch_data(conobject):
    cur=conobject.cursor()
    cur.execute("select * from employee")
    for i in cur:
        print(i)
    print('the data are printed')

#fetch_data(conobject)

def update_data(conobject):
    cur=conobject.cursor()
    cur.execute("update employee set name='santhosh' where id=3")
    print('update is successful')
    conobject.commit()

#update_data(conobject)
#fetch_data(conobject)

def delete_data(conobject):
    cur=conobject.cursor()
    cur.execute("delete from employee where id=3")
    print('deleted is successfully')
    conobject.commit()

delete_data(conobject)
fetch_data(conobject)


