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
# Note: We are now working with lists of dictionaries, not lists of objects.

def add_teacher(name, speciality):
    """Adds a teacher dictionary to the data store."""
    # Gets the next teacher ID
    teacher_id = app_data['next_teacher_id']
    # Creates a new teacher dictionary
    new_teacher = {"id": teacher_id, "name": name, "speciality": speciality}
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
    # If found, use the .remove() method on the list to delete it.
    # A list comprehension is a clean way to do this:
    # app_data['teachers'] = [s for s in app_data['teachers'] if s['id'] != teacher_id]

def add_student(name, instrument):
    """Adds a student dictionary to the data store."""
    # Gets the next student ID
    student_id = app_data['next_student_id']
    # Creates a new student dictionary
    new_student = {"id": student_id, "name": name, "instrument": instrument}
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

# --- New Receptionist Features ---
def check_in(student_id, course_id, timestamp=None):
    """Records a student's attendance for a course."""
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
