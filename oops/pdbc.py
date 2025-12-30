def add_student():
    s_id=input("enter id here:--")
    s_name=input("enter name here:--").strip().lower()
    s_age=int(input("enter age here:--"))
    s_year=int(input("enter  passout year here:--"))
    s_branch=input("enter branch  here:--").strip().lower()
    
while True:
    print("choose below options")
    print("1.add student")
    print("2.get student")
    print("3.update student")
    print("4.delete student")
    
    op=int(input("enter your option number here:--"))
    if op==1:
        add_student()
    
