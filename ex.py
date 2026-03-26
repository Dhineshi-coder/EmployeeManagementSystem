from tkinter import messagebox
from tkinter import *
from tkinter import ttk
import mysql.connector
c=mysql.connector.connect(host="localhost",user="root",password="",database="employee")
h=c.cursor()
root=Tk()
root.title("employee management system")
root.geometry("1000x600")

def getData(event):
    selected_row=tv.focus()
    data=tv.item(selected_row)
    global row
    row=data['values']
    if not row:
        return
    name.set(row[1])
    age.set(row[2])
    doj.set(row[3])
    email.set(row[4])
    gender.set(row[5])
    contact.set(row[6])
    txtAddress.delete(1.0, END)
    if len(row) > 7:
        txtAddress.insert(END, row[7])

def fetch():
    h.execute("SELECT * FROM employee2")
    rows = h.fetchall()
    return rows


def displayAll():
    tv.delete(*tv.get_children())
    for row in fetch():
        tv.insert("", END, values=row)


def add_employee():
    name = txtName.get()
    age = txtAge.get()
    doj = txtDoj.get()
    email = txtEmail.get()
    gender = comboGender.get()
    contact = txtContact.get()
    address = txtAddress.get(1.0, END)
    query = "insert into employee2(Name,Age,DOJ,Email,Gender,Contact,Address) values (%s,%s,%s,%s,%s,%s,%s)"
    h.execute(query, (name, age, doj, email, gender, contact, address))
    c.commit()
    messagebox.showinfo("Success", "Employee successfully added to database")
    displayAll()
    clearAll()


def update_employee():
    if not tv.focus():
        messagebox.showerror("Error", "Select a record first")
        return

    id = row[0]
    name1 = txtName.get()
    age1 = txtAge.get()
    doj1= txtDoj.get()
    email1 = txtEmail.get()
    gender1 = comboGender.get()
    contact1 = txtContact.get()
    address1 = txtAddress.get(1.0, END)
    query = """UPDATE employee2 SET Name=%s, Age=%s,  DOJ=%s,  Email=%s,  Gender=%s,  Contact=%s, Address=%s WHERE ID=%s"""
    h.execute(query,(name1, age1, doj1, email1, gender1, contact1, address1,id))
    c.commit()
    messagebox.showinfo("Success", "Employee Updated successfully ")
    displayAll()
    clearAll()




def delete_employee():
    if not tv.focus():
        messagebox.showerror("Error", "Select a record first")
        return

    id = row[0]

    query = "DELETE FROM employee2 WHERE ID=%s"
    h.execute(query,(id,))
    c.commit()
    messagebox.showinfo("Success", "Employee successfully added to database")
    displayAll()
    clearAll()



def clearAll():
    name.set('')
    age.set('')
    doj.set('')
    email.set('')
    gender.set('')
    contact.set('')
    txtAddress.delete(1.0,END)


name=StringVar()
age=StringVar()
doj=StringVar()
email=StringVar()
gender=StringVar()
contact=StringVar()

entries_frame = Frame(root,bg="#535c68",)
entries_frame.pack(side=TOP,fill=X)
title=Label(entries_frame,text='EMPLOYEE MANAGEMENT SYSTEM',font=('arial',15,'bold'),bg="#535c68",fg="white")
title.grid(row=0,column=1,padx=10,pady=10)

lalName=Label(entries_frame,text='Name:',font=('time',10,),bg="#535c68",fg="white")
lalName.grid(row=1,column=0,padx=10,pady=10,sticky='W')
txtName=Entry(entries_frame,textvariable=name,font=('time',10,),width=30)
txtName.grid(row=1,column=1,padx=10,pady=10, sticky='W')

lalAge=Label(entries_frame,text='Age:',font=('time',10,),bg="#535c68",fg="white")
lalAge.grid(row=1,column=2,padx=10,pady=10,sticky='W')
txtAge=Entry(entries_frame,textvariable=age,font=('time',10,),width=30)
txtAge.grid(row=1,column=3,padx=10,pady=10, sticky='W')

lalDoj=Label(entries_frame,text='D.O.J:',font=('time',10,),bg="#535c68",fg="white")
lalDoj.grid(row=2,column=0,padx=10,pady=10,sticky='W')
txtDoj=Entry(entries_frame,textvariable=doj,font=('time',10,),width=30)
txtDoj.grid(row=2,column=1,padx=10,pady=10, sticky='W')

lalEmail=Label(entries_frame,text='Eamil:',font=('time',10,),bg="#535c68",fg="white")
lalEmail.grid(row=2,column=2,padx=10,pady=10,sticky='W')
txtEmail=Entry(entries_frame,textvariable=email,font=('time',10,),width=30)
txtEmail.grid(row=2,column=3,padx=10,pady=10, sticky='W')

lalGender=Label(entries_frame,text='Gender:',font=('time',10,),bg="#535c68",fg="white")
lalGender.grid(row=3,column=0,sticky='W',padx=10,pady=10)
comboGender=ttk.Combobox(entries_frame,font=('time',10,),textvariable=gender,state='readonly',width=27)
comboGender['values']=('Male','Female')
comboGender.grid(row=3,column=1,padx=10,pady=10,sticky='W')

lalContact=Label(entries_frame,text='Contact:',font=('time',10,),bg="#535c68",fg="white")
lalContact.grid(row=3,column=2,padx=10,pady=10,sticky='W')
txtContact=Entry(entries_frame,textvariable=contact,font=('time',10,),width=30)
txtContact.grid(row=3,column=3,padx=10,pady=10, sticky='W')

lalAddress=Label(entries_frame,text='Address:',font=('time',10,),bg="#535c68",fg="white")
lalAddress.grid(row=4,column=0,padx=10,pady=10,sticky='W')

txtAddress=Text(entries_frame,width=85,height=5,font=('time',10,))
txtAddress.grid(row=5,column=0,columnspan=4,padx=10,pady=10, sticky='W')


btn_frame=Frame(entries_frame,bg="#535c68")
btn_frame.grid(row=6,column=0,columnspan=4,padx=10,pady=10, sticky='W')
btnAdd=Button(btn_frame,command=add_employee,text="Add Details",width=15,font=('time',10,'bold'),fg='white',bg='#16a085',bd=0)
btnAdd.grid(row=0,column=0)

btnAdd=Button(btn_frame,command=update_employee,text="Update Details",width=15,font=('time',10,'bold'),fg='white',bg='#2980b9',bd=0)
btnAdd.grid(row=0,column=1,padx=10)

btnAdd=Button(btn_frame,command=delete_employee, text="Delete Details",width=15,font=('time',10,'bold'),fg='white',bg='#c0392b',bd=0)
btnAdd.grid(row=0,column=2,padx=10)

btnAdd=Button(btn_frame,command=clearAll,text="clear Details",width=15,font=('time',10,'bold'),fg='white',bg='#f39c12',bd=0)
btnAdd.grid(row=0,column=3,padx=10)

tree_frame=Frame(root)
tree_frame.place(x=0,y=365)
style = ttk.Style()
style.configure('mystyle.Treeview',font=('time',10,'bold'),rowheight=50)
style.configure('mystyle.Treeview.Heading',font=('time',10,'bold'))

tv=ttk.Treeview(tree_frame,columns=(1,2,3,4,5,6,7,8),style='mystyle.Treeview')
tv.heading('1', text='ID')
tv.column('1', width=50)
tv.heading('2', text='Name')
tv.column('2', width=150)
tv.heading('3', text='Age')
tv.column('3', width=50)
tv.heading('4', text='D.O.J')
tv.column('4', width=130)
tv.heading('5', text='Email')
tv.column('5', width=180)
tv.heading('6', text='Gender')
tv.column('6', width=80)
tv.heading('7', text='Contact')
tv.column('7', width=100)
tv.heading('8', text='Address')
tv.column('8', width=300)
tv['show'] = 'headings'
tv.bind("<ButtonRelease-1>",getData)
tv.pack(fill=X)

displayAll()
root.mainloop()