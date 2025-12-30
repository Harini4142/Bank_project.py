import mysql.connector
#-----------Database connections---------
db_connect=mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="Hari"
)
cursorObj=db_connect.cursor()
#--------Admin Functions--------
admin_username="admin"
admin_password="admin123"
#print(db_connect,"db conect the successfully.......")
def add_student():
    s_id=input("enter student id here:--")
    s_name=input("enter name here:--").strip().lower()
    s_age=int(input("enter age here:--"))
    s_year=int(input("enter  passout year here:--"))
    s_branch=input("enter branch  here:--").strip().lower()

    query="insert into students (s_id,s_name,s_age,s_year,s_branch) values (%s,%s,%s,%s,%s)"
    cursorObj.execute(query,(s_id,s_name,s_age,s_year,s_branch))
    db_connect.commit()
    print("student added successfully.....")
def get_student_admin():
    wantStu=input("enter student name here to get...")
    cursorObj.execute("select * from students where s_name=%s",(wantStu,))
    data=cursorObj.fetchone()
    if data:
        print("student details:",data)
    else:
        print("student not found")
    db_connect.commit()
    print(data,"data....")
def update_student():
    UPStuId=input("enter student id here to update...")
    upage=int(input("enter new age..."))
    upbrach=input("enter new branch....").upper()
    query="update students set s_age=%s,s_branch=%s where s_id=%s"
    # cursorObj.execute(query,(UPStuId,upage,upbrach))
    cursorObj.execute(query, (upage, upbrach, UPStuId))
    db_connect.commit()
    if cursorObj.rowcount>0:
        print("student updated successfully")
    else:
        print("student not found")
def delete_student():
    delStuId=input("enter stu id here to delete...")
    # delStuname=input("enter stu name here to update...")
    cursorObj.execute("DELETE FROM students WHERE s_id=%s",(delStuId,))
    db_connect.commit()
    if cursorObj.rowcount>0:
        print("student deleted successfully")
    else:
        print("student not found")
#-----------student functions-----
def get_student_student():
    sid=input("enter your student id:")
    cursorObj.execute("SELECT * FROM students WHERE s_id=%s ",(sid,))
    data=cursorObj.fetchone()
    if data:
        print("your details:",data)
    else:
        print("student not found") 
#------admin menu-----
def admin_menu():
    while True:
        print("admin menu--")
        print("1.add student")
        print("2.get student")
        print("3.update student")
        print("4.delete student")
        print("5.logout")
        
        op=int(input("enter your option number here:--"))
        if op==1:
            add_student()
        elif op==2:
            get_student_admin()
        elif op==3:
            update_student()
        elif op==4:
            delete_student()
        elif op==5:
            break
        else:
            print("invalid option")
#---student menu-------
def student_menu():
    while True:
        print("\n--- Student Menu ---")
        print("1. View my details")
        print("2. Logout")

        choice = int(input("Enter option: "))

        if choice == 1:
            get_student_student()
        elif choice == 2:
            print("Student logged out")
            break
        else:
            print("Invalid option")
#---------------login system-------
while True:
    print("login system----")
    print("1.admin login")
    print("2.student login")
    print("3.exit")
    role=int(input("choose your role...."))
    if role==1:
        username=input("enter admin username:")
        password=input("enter admin password:")
        if username==admin_username and password==admin_password:
            print("admin login successfully...")
            admin_menu()
        else:
            print("invalid admin cedentials.")
    elif role==2:
        print("student login")
        student_menu()
    elif role==3:
        print("Thank you!")  
        break
    else:
        print("invalid choice")  
            

        
