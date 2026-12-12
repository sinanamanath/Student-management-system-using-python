class Detailes:
    def __init__(self,name,age,id):
        self.name = name
        self.age = age
        self.id = id

students = []
print("\n----- STUDENT MANAGEMENT SYSTEM -----\n")
while True:
    print("-- OPTION FOR YOU --")
    print("1.Add Student Informations\n2.Delete Student information\n3.Total Student Information\n4.Exit\n")

    try:
        option = int(input("Enter the option which you want = "))
        if option >4 or option <1:
            print("Invalid option\n")
        else:
            print("\n")
            

            match option:
                case 1:
                        print("----ADD STUDENT INFORMATION----")
                        num = int(input("number of student you want to add = "))
                        if num <=0:
                            print("The adding student number's must be more than 0")
                        else:
                            strt = 1
                            while strt<=num:
                                print("Student :",strt)
                                name = input("Name of the Student = ").strip()
                                age = int(input("Age of the Student = "))
                                id = int(input("Id of the Student = "))
                                dup = False
                                for i in students:
                                    if i.id == id:
                                        dup = True
                                        break
                                if dup:
                                    print("Enter your unique id\n")
                                elif not name.replace(" ", "").isalpha():
                                    print("Name must contain only alphabets\n")
                                elif not (len(str(id)) == 8 and str(id).startswith("126")):
                                    print("Enter the valid id\n")
                                elif age < 17 or age > 23:  
                                    print("Enter the valid age\n")
                                else:
                                    student = Detailes(name,age,id)
                                    strt +=1
                                    students.append(student)

                            print("---- Stored student informations ----\n")
                            for i,j in enumerate(students ,start=1):
                                print("\n")
                                print("-- Student ",i,"--")
                                print(f"Student name : {j.name}")
                                print(f"Student age : {j.age}")
                                print(f"Student Id : {j.id}\n")
                case 2:
                    print("----DELETE STUDENT INFORMATION----")
                    dele = int(input("Enter the id of the student you want to delete = "))
                    found = False
                    for i in students:
                        if i.id == dele:
                            print("are going to delete this student information\n")
                            print(f"Name of the student : {i.name}")
                            print(f"Age of the student : {i.age}")
                            print(f"Id of the student : {i.id}\n")
                            while True:
                                op = input("Y/N = ")
                                if op == "y" or op == "Y":                    
                                    students.remove(i)
                                    print("Student information deleted\n")
                                    found = True
                                    break
                                elif op == "n" or op == "N":
                                    print("deletion cancelled\n")
                                    found = True
                                    break
                                else:
                                    print("Enter Y or N\n")

                    if not found:
                            print("This student is not found in the data's\n")
                case 3:
                    print("----TOTAL STUDENTS INFORMATION----\n")
                    for num,inf in enumerate(students,start=1):
                        print("Student",num,":")
                        print("Student name :",inf.name)
                        print("Student age :",inf.age)
                        print("Student id :",inf.id,'\n')
                    print("Total number of students :",num,'\n')
                case 4:
                    print("Program Excited\n")
                    break
    except ValueError:
        print("Enter the number\n")
    except Exception:
        print("Error found\n")                