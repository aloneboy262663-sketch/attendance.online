import json
from datetime import datetime

#Load data from file 
def load_data():
    try:
        with open("attendance.json","r") as f:
            return json.load(f)
    except:
        return{}
    
#Save data to file
def save_data(data):
    with  open ("attendance.json","w") as f:
        json.dump(data, f, indent=4)

#Add student
def add_student(name):
    data = load_data()
    if name not in data:
        data[name] = []
        save_data(data)
        print(f"{name} added successfully!")
    else:
        print("Student already exicts.")

#Mark attendance
def marks_attendance(name):
    data =load_data()
    if name in data:
        today = datetime.now().strftime("%Y-%m-%d")
        if today not in data[name]:
            data[name].append(today)
            save_data(data)
            print(f"Attendace marked for {name}")
        else:
            print("Attendance already marked today. ")
    else:
        print("Student not found.")

#view attendance
def view_attendance():
    data = load_data()
    for name, days in data.items():
        print(f"{name}: {len(days)} days present")
        print("Dates: ", days)
        print("_"*30)

#main menu
while True:
    print("\n---- Student Attendance System.")
    print("1.Add Student.")
    print("2.Marks Attendance.")
    print("3.View attendance.")
    print("4.Exit.")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        add_student(name)
    
    elif choice == "2":
        name = input("Enter student name: ")
        marks_attendance(name)

    elif choice == "3":
        view_attendance()

    elif choice == "4":
        print("Exiting......")
        break
    
    else:
        print("Invalid choice!")