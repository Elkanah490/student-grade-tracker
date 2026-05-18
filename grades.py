FILENAME= "grades.txt"
grades= []

def load_grades():
    students=[]

    try:
        with open(FILENAME, "r") as f:
            for line in f:
                line=line.strip()
                if line:
                    name, grades_str = line.split("|")      
                    grades_list = grades_str.split(",")       
                    grades = [int(g) for g in grades_list]    
                    students.append({"name": name, "grades": grades})

    except FileNotFoundError:
        pass
    return students

def save_grades(students):
    with open(FILENAME,"w") as f:
        for student in students:
            grades_str=",".join(str(g) for g in student['grades'])
            line =f"{student['name']}|{grades_str}\n"
            f.write(line) 

def add_student(students):
    print("\n--- Add Student ---")
    name=input("Name: ").strip()
    grades_input=input("Grades: ").strip()

    if not name:
        print("Name cannot be empty.")
        return
    
    try:
        grades = [int(g.strip()) for g in grades_input.split(",")]

    except ValueError:
        print("Invalid grades. Please enter numbers only e.g. 85,92,78")
        return
    
    students.append({"name": name, "grades": grades })
    save_grades(students)
    print(f"Student '{name}' added succesfully.")


def view_students(students):
    print("---All Students---")

    if not students:
        print("No students found")
        return
    for i, student in enumerate(students):
        average=sum(student['grades']) / len(student['grades'])
        print(f"{i + 1}.{student['name']}")
        print(f" Grades : {student['grades']}")
        print(f" Average : {average:.2f}")
        print()

def find_student(students, name):
    name=name.lower()
    for student in students:
        if student["name"].lower()==name:
            return student
    return None

def search_student(students):
    print("----Search Student----")
    name=input("enter name to search ").strip()
    student=find_student(students,name)
   

    if student:
        average = sum(student['grades']) / len(student['grades'])
        print(f"\nFound:")
        print(f"  Name  : {student['name']}")
        print(f"  Grades : {student['grades']}")
        print(f"  Average : {average:.2f}")

    else:
        print(f"No student found with name '{name}'.")

def delete_student(students):
    print("\n---Delete Student:---")
    name=input("Enter name to delete").strip()
    student = find_student(students, name)

    if student:
        students.remove(student)
        save_grades(students)
        print(f"Student '{student['name']}' deleted.")
    else:
        print(f"No student found with name '{name}'.")

def top_perfomer(students):
    print("\n--- Top Performer ---")
    if not students:
        print("No students found.")
        return
    top=None
    for student in students:
        average = sum(student['grades']) / len(student['grades'])
        if top is None or average > sum(top['grades']) / len(top['grades']):
            top = student
    top_average = sum(top['grades']) / len(top['grades']) 
    print(f"Top perfomer: {top['name']}")
    print(f"Grades:{top['grades']}")
    print(f"Average:{top_average:.2f}")


def show_menu():
    print("\n========== GRADE CHECKER ==========")
    print("1. Add student")
    print("2. View all Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Top Perfomer")
    print("6. Exit")
    print("==================================")

def main():
    grades=load_grades()
    print(f"Loaded {len(grades)} student(s).")

    while True:
        show_menu()
        choice = input("Choose an option(1-6): ").strip()
        if choice == "1":
            add_student(grades)
        elif choice == "2":
            view_students(grades)
        elif choice == "3":
            search_student(grades)
        elif choice == "4":
            delete_student(grades)
        elif choice == "5":
            top_perfomer(grades)
        elif choice=="6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()