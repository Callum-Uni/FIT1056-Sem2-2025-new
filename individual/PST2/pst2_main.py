# pst2_main.py - The Persistent Application

import json
import datetime

DATA_FILE = "msms.json"
app_data = {} # This global dictionary will hold ALL our data.

# --- Core Persistence Engine ---
def load_data(path=DATA_FILE):
    """Loads all application data from a JSON file."""
    global app_data
    try:
        with open(path, 'r') as f:
            # Uses json.load(f) to load the file's content into the global 'app_data' variable.
            app_data = json.load(f)
            print("Data loaded successfully.")
    except FileNotFoundError:
        print("Data file not found. Initializing with default structure.")
        # If the file doesn't exist, initializes 'app_data' with a default dictionary.
        app_data = {
            "students": [],
            "teachers": [],
            "attendance": [],
            "next_student_id": 1000,
            "next_teacher_id": 1
        }

def save_data(path=DATA_FILE):
    """Saves all application data to a JSON file."""
    # Opens the file at 'path' in write mode.
    # Writes the global 'app_data' dictionary to the file.
    # Uses the 'indent=4' argument in json.dump() to make the file readable.
    with open(path, 'w') as f:
        json.dump(app_data, f, indent=4)
    print("Data saved successfully.")



# --- Full CRUD for Core Data ---

def add_teacher(name, speciality):
    """Adds a teacher dictionary to the data store."""
    # Gets the next teacher ID
    teacher_id = app_data['next_teacher_id']
    # Creates a new teacher dictionary
    new_teacher = {"id": teacher_id, "name": name, "speciality": [speciality]}
    # Appends the new dictionary
    app_data['teachers'].append(new_teacher)
    # Increments the 'next_teacher_id'
    app_data['next_teacher_id'] += 1
    print(f"Core: Teacher '{name}' added.")

def update_teacher(teacher_id, **fields):
    """Finds a teacher by ID and updates their data with provided fields."""
    # Loops through the app_data['teachers'] list.
    for teacher in app_data['teachers']:
        if teacher['id'] == teacher_id:
            # Uses the .update() method on the teacher dictionary to apply the 'fields'.
            teacher.update(fields)
            print(f"Teacher {teacher_id} updated.")
            return
    print(f"Error: Teacher with ID {teacher_id} not found.")

def remove_teacher(teacher_id):
    """Removes a teacher from the data store."""
    # Finds the teacher dictionary in app_data['teachers'] with the matching ID.
    for teacher in app_data['teachers']:
        if teacher['id'] == teacher_id:
            app_data['teachers'] = [teacher for teacher in app_data['teachers'] if teacher['id'] != teacher_id]
            teacher_found = True
            break
    if teacher_found:
        print(f"Teacher with ID {teacher_id} removed.")
    else:
        print(f"Error: Teacher with ID {teacher_id} not found.")

def add_student(name, instrument):
    """Adds a student dictionary to the data store."""
    # Gets the next student ID
    student_id = app_data['next_student_id']
    # Creates a new student dictionary
    new_student = {"id": student_id, "name": name, "enrolled_in": [instrument]}
    # Appends the new dictionary
    app_data['students'].append(new_student)
    # Increments the 'next_student_id'
    app_data['next_student_id'] += 1
    print(f"Core: Student '{name}' added.")

def update_student(student_id, **fields):
    """Finds a student by ID and updates their data with provided fields."""
    # Loops through the app_data['students'] list.
    for student in app_data['students']:
        if student['id'] == student_id:
            # Uses the .update() method on the student dictionary to apply the 'fields'.
            student.update(fields)
            print(f"Student {student_id} updated.")
            return
    print(f"Error: Student with ID {student_id} not found.")

def remove_student(student_id):
    """Removes a student from the data store."""
    # Finds the student dictionary in app_data['students'] with the matching ID.
    for student in app_data['students']:
        if student['id'] == student_id:
            app_data['students'] = [student for student in app_data['students'] if student['id'] != student_id]
            student_found = True
            break
    if student_found:
        print(f"Student with ID {student_id} removed.")
    else:
        print(f"Error: Student with ID {student_id} not found.")



# --- New Receptionist Features ---
def check_in(student_id, course_id, timestamp=None):
    """Records a student's attendance for a course."""
    # Check if student exists
    student_exists = any(student['id'] == student_id for student in app_data['students'])
    if not student_exists:
        print(f"Error: Student with ID {student_id} not found.")
        return
    
    if timestamp is None:
        # Gets the current time as a string
        timestamp = datetime.datetime.now().isoformat()
    
    # Creates a check-in record dictionary.
    check_in_record = {
        "student_id": student_id,
        "course_id": course_id,
        "timestamp": timestamp
    }
    # Appends this new record
    app_data['attendance'].append(check_in_record)
    print(f"Receptionist: Student {student_id} checked into {course_id}.")

def print_student_card(student_id):
    """Creates a text file badge for a student."""
    # Finds the student dictionary in app_data['students'].
    student_to_print = None
    for s in app_data['students']:
        if s['id'] == student_id:
            student_to_print = s
            break
    
    if student_to_print:
        # Creates a filename
        filename = f"{student_id}_card.txt"
        # Opens the file in write mode.
        with open(filename, 'w') as f:
            # Writes the student's details to the file in a nice format.
            f.write("========================\n")
            f.write(f"  MUSIC SCHOOL ID BADGE\n")
            f.write("========================\n")
            f.write(f"ID: {student_to_print['id']}\n")
            f.write(f"Name: {student_to_print['name']}\n")
            f.write(f"Enrolled In: {', '.join(student_to_print.get('enrolled_in', []))}\n")
        print(f"Printed student card to {filename}.")
    else:
        print(f"Error: Could not print card, student {student_id} not found.")

def list_teachers():
    # Loops through every student and prints them
    for teacher in app_data['teachers']:
        print(f"\nID: {teacher['id']}, Name: {teacher['name']}\nTeaches: {', '.join(teacher.get('speciality', []))}")

def list_students():
    # Loops through every student and prints them
    for student in app_data['students']:
        print(f"\nID: {student['id']}, Name: {student['name']}\nEnrolled In: {', '.join(student.get('enrolled_in', []))}")



# --- Main Application Loop ---
def main():
    """Main function to run the MSMS application."""
    load_data() # Load all data from file at startup.

    while True:
        print("\n===== MSMS v2 (Persistent) =====")
        print("1. Add Teacher")
        print("2. Add Student")
        print("3. Update Teacher Info")
        print("4. Update Student Info")
        print("5. Check-in Student")
        print("6. Print Student Card")
        print("7. Remove Teacher")
        print("8. Remove Student")  
        print("9. List All Teachers")
        print("10. List All Students")
        print("q. Quit and Save")
        
        choice = input("Enter your choice: ")
        
        made_change = False # A flag to track if we need to save
        if choice == '1':
            # Gets name and speciality for new teacher.
            name = input("Enter new Teacher name: ")
            speciality = input("Enter new Teacher speciality: " )
            add_teacher(name,speciality)
            made_change = True
        elif choice == '2':
            # Gets name and instrument for new student.
            name = input("Enter new Student name: ")
            instrument = input("Enter new Student instrument: " )
            add_student(name,instrument)
            made_change = True
        elif choice == '3':
            # Gets teacher_id and new details, then call update_teacher().
            try:
                teacher_id = int(input("Enter Teacher ID: "))
                name = input("Enter new name (leave blank to keep current): ")
                speciality = input("Enter new speciality (leave blank to keep current): ")
                # Only pass the fields that have non-empty values
                fields = {}
                if name:
                    fields['name'] = name
                if speciality:
                    fields['speciality'] = speciality
                if fields:
                    update_teacher(teacher_id, **fields)
                    made_change = True
                else:
                    print("No changes made.")
            except ValueError:
                print(f"\nInvalid ID. Please enter a number.")
        elif choice == '4':
            # Gets student_id and new details, then call update_student().
            try:
                student_id = int(input("Enter Student ID: "))
                name = input("Enter new name (leave blank to keep current): ")
                instrument = input("Enter new instrument (leave blank to keep current): ")
                # Only pass the fields that have non-empty values
                fields = {}
                if name:
                    fields['name'] = name
                if instrument:
                    fields['instrument'] = instrument
                if fields:
                    update_student(student_id, **fields)
                    made_change = True
                else:
                    print("No changes made.")
            except ValueError:
                print(f"\nInvalid ID. Please enter a number.")
        elif choice == '5':
            # Gets student_id and course_id from user, then call check_in().
            try:
                student_id = int(input("Enter Student ID: "))
                course_id = input("Enter Course ID: ")
                check_in(student_id, course_id)
                made_change = True
            except ValueError:
                print(f"\nInvalid ID. Please enter a number.")
        elif choice == '6':
            # Gets student_id, then call print_student_card().
            try:
                student_id = int(input("Enter Student ID: "))
                print_student_card(student_id)
            except ValueError:
                print(f"\nInvalid ID. Please enter a number.")    
            # No change made, so no save needed
        elif choice == '7':
            # Gets teacher_id, then call remove_teacher().
            try:
                teacher_id = int(input("Enter Teacher ID to remove: "))
                remove_teacher(teacher_id)
                made_change = True
            except ValueError:
                print(f"\nInvalid ID. Please enter a number.") 
        elif choice == '8':
            # Gets student_id, then call remove_student().
            try:
                student_id = int(input("Enter Student ID to remove: "))
                remove_student(student_id)
                made_change = True
            except ValueError:
                print(f"\nInvalid ID. Please enter a number.")
        elif choice == '9':
            list_teachers()
        elif choice == '10':
            list_students()
        elif choice.lower() == 'q' or choice.lower() == 'quit':
            print("Saving final changes and exiting.")
            break
        else:
            print("Invalid choice.")
            
        if made_change:
            save_data() # Save the data immediately after any change.

    save_data() # One final save on exit.

# --- Program Start ---
if __name__ == "__main__":
    main()