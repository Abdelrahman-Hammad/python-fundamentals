grades = {}
#print(grades["David"])
##grades["Ali"] = 54
#print (len(grades))
#for name, grade in grades.items():
  #  print(name,grade)
print("Grades Manager Program")
def add_student(name , grade):
    if name in grades:
        print(f"{name} already exists. Updating grade to {grade}.")
    print(f"Added {name} with grade {grade}") 
    grades[name] = grade 
def show_all_students():
    if not grades:
        print("No students yet.")
        return
    for name, grade in grades.items():
        print(name, grade)
def show_average_grade() :
    if not grades:
        print("No students yet.")
        return
    total = sum(grades.values())
    average = total / len(grades)
    print(f"The average grade is: {average:.2f}")       
def show_highest_and_lowest_grade():
    if not grades:
            print("No students yet.")
            return
    highest_grade = max(grades.values())
    lowest_grade = min(grades.values())
    highest_students = [name for name, grade in grades.items() if grade == highest_grade]
    lowest_students = [name for name, grade in grades.items() if grade == lowest_grade]
    print(f"The highest grade is: {highest_grade}, achieved by: {', '.join(highest_students)}")
    print(f"The lowest grade is: {lowest_grade}, achieved by: {', '.join(lowest_students)}")
def remove_student(name):
        if name in grades:
            del grades[name]
            print(f"Removed {name} from the grades list.")
        else:
            print(f"{name} not found in the grades list.")
while True:            
    print("\nChoice your option:")
    print("1. Add a student and grade")
    print("2. Show all students and grades")
    print("3. Show average grade")
    print("4. Show highest and lowest grade")
    print("5. Remove a student")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")
    if choice == "1":
        name = input("Enter the student's name: ")
        if name == "":
            print("Name cannot be empty.")
            continue
        try :
           grade = float(input("Enter the student's grade: "))
        except ValueError:
            print("Invalid grade. Please enter a numeric value.")
            continue    
        if grade < 0 or grade > 100:
            print("Invalid grade. Please enter a value between 0 and 100.")
            continue  
        add_student(name, grade)
    elif choice == "2":
        show_all_students()
    elif choice == "3":
        show_average_grade()
    elif choice == "4":
        show_highest_and_lowest_grade()
    elif choice == "5":
        name = input("Enter the student's name to remove: ")
        remove_student(name)
    elif choice == "6":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")