# student management app

import time
import json
import os

file_name = "database.json"

if not os.path.exists(file_name):
    with open(file_name, "w") as file:
        json.dump({"students": []}, file)
def load():
    try:
        with open(file_name , "r") as file:
            return json.load(file)
    except Exception as e:
        print(e)

def save (loadtask):
    try:
        with open(file_name , "w" )as file:
            return json.dump( loadtask , file)   
        
    except Exception as e:
        print(e)

def viewstudentlist(loadtask):

    
    studentlist = loadtask["students"]

    if len(studentlist) == 0 :
        print("No Data to be displayed")
    else :
        print("Data of Students is :")
        for indx , students in enumerate(studentlist):
            time.sleep(1)
            print(f"\nStudent {indx + 1} : ")
            print(f"ID    : {students['id']}")
            print(f"Name  : {students['name']}")
            print(f"Age   : {students['age']}")
            print(f"Marks : {students['marks']}")

def addstudent(loadtask):
    
    try :
        time.sleep(1)
        id_ask = int(input("Write student ID : "))
    except ValueError:
        time.sleep(1)
        print("ID must be in number " )
        return

    for student in loadtask["students"]:
        if student["id"] == id_ask:
            time.sleep(1)
            print("Student ID already exists")
            return
    time.sleep(1)
    name_ask = input("Write student name : ").strip()
    if not name_ask :
        time.sleep(1)
        print("Name can not be empty")
        return

    time.sleep(1)
    try:
        time.sleep(1)
        age_ask = int(input("Write student age : "))
        if not (0 < age_ask < 120):
            print("Enter a realistic age")
            return
    except ValueError:
        time.sleep(1)
        print("Age must be in number")
        return

    time.sleep(1)
    try:
        time.sleep(1)
        mark_ask = int(input("Write student marks : "))
    except ValueError:
        time.sleep(1)
        print("Marks must be in number")
        return
     
   
    loadtask["students"].append({"id":id_ask , "name" : name_ask , "age" : age_ask , "marks" : mark_ask})
    save(loadtask)
    time.sleep(1)
    print("Student added successfully!")
    
def updatedata(loadtask):
    studentlist = loadtask["students"]
    
    try:
        time.sleep(1)
        id_ask2 = int(input("Enter the ID of student you want to update data of : "))
    except ValueError:
        time.sleep(1)
        print("ID should be in numbers : ")
        return

    found = False

    for student in studentlist :
        
        if id_ask2 == student["id"] :
            time.sleep(1)
            print("Student found ! ")
            found = True
            time.sleep(1)
            print(f"Student Data is ; \n\n {student}" )
            time.sleep(1)

            ask2 = (input("What you want to update : 1 . Name  2. Marks  3. Age  :   ")).strip().lower()

            if ask2 in ["1","name","first"]:
                time.sleep(1)
                new_name = input("Write student's new name : ").strip()
                if not new_name:
                    time.sleep(1)
                    print("Name cannot be empty")
                    return
                student["name"] = new_name
                save(loadtask)
                time.sleep(1)
                print("Student updated successfully!")

            elif ask2 in ["2","marks"]:
                try :
                    time.sleep(1)
                    student["marks"] = int(input("Enter new marks : "))
                    save(loadtask)
                    time.sleep(1)
                    print("Student updated successfully!")
                except ValueError:
                    time.sleep(1)
                    print("Enter marks correctly ")
                    return
            elif ask2 in ["3","age"]:
                try :
                    time.sleep(1)
                    age_ask2 = int(input("Enter new age : "))
                    if not (0 < age_ask2 < 120):
                        time.sleep(1)
                        print("Enter a realistic age")
                        return
                    student["age"] = age_ask2
                    save(loadtask)
                    time.sleep(1)
                    print("Student updated successfully!")
                except ValueError:
                    time.sleep(1)
                    print("Enter age correctly ")
                    return
            else:
                time.sleep(1)
                print("Enter a valid choice")
            
            break
    if not found :
        time.sleep(1)
        print("Student not found")
                  
def deletedata(loadtask):
    studentlist = loadtask["students"]
    
    try:
        time.sleep(1)
        id_ask2 = int(input("Enter the ID of student you want to delete : "))
    except ValueError:
        time.sleep(1)
        print("ID should be in numbers : ")
        return

    found = False

    for student in studentlist :
        if id_ask2 == student["id"] :
            time.sleep(1)
            print("Student found ! ")
            found = True
            studentlist.remove(student)
            save(loadtask)
            time.sleep(1)
            print("Student deleted successfully!")
            break   
    if not found :
        time.sleep(1)
        print("Student not found")

def main ():
    loadtask = load()
    
    while True :
        time.sleep(1)
        print("\nWhat you want to do . \n1.Add new student Data \n2.View students Data \n3.Update students Data  \n4.Delete students Data \n5.EXIT")
        
        time.sleep(1)
        choice = input("\nTell me your choice : ").strip()

        if choice == "1":
            addstudent(loadtask) 
        elif choice == "2":
            viewstudentlist(loadtask)
        elif choice == "3":
            updatedata(loadtask)
        elif choice == "4":
            deletedata(loadtask)
        elif choice == "5":
            time.sleep(1)
            print("Bye!")
            break
        else:
            time.sleep(1)
            print("Give a choice between ; 1 , 2 , 3 ,4 and 5 :  ")

if __name__ == "__main__":
    main()
           

## author : harsh attrishi
