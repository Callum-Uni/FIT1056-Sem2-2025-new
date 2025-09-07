# main.py - The View Layer
from app.schedule import ScheduleManager

def front_desk_daily_roster(manager, day):
    """Displays a pretty table of all lessons on a given day."""
    print(f"\n--- Daily Roster for {day} ---")
    lessons = manager.get_lessons_by_day(day)
    if not lessons:
        print("No lessons scheduled.")
        return
    for lesson in lessons:
        print(f"{lesson['start_time']} | {lesson['course_name']} ({lesson['instrument']}) "
              f"with {lesson['teacher_name']} in {lesson['room']}")

def switch_course(manager, student_id, from_course_id, to_course_id):
     manager.switch_student_course(student_id, from_course_id, to_course_id)

def main():
    """Main function to run the MSMS application."""
    manager = ScheduleManager() 
    
    while True:
        print("\n===== MSMS v3 (Object-Oriented) =====")
        print('1: Daily Roster')
        print('2: Switch Course')
        print('q: Quit')

        choice = input("Enter choice: ")
        if choice == '1':
            day = input("Enter day (e.g., Monday): ")
            front_desk_daily_roster(manager, day)
        elif choice == '2':
            try:
                student_id = int(input("Enter student ID: "))
                from_course_id = int(input("Enter current course ID: "))
                to_course_id = int(input("Enter new course ID: "))
                switch_course(manager, student_id, from_course_id, to_course_id)
            except ValueError:
                print("Please enter a valid ID")
             

        elif choice.lower() == 'q' or choice.lower() == 'quit':
            break
        
if __name__ == "__main__":
    main()