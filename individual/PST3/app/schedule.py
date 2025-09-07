import json
import datetime
from app.student import StudentUser
from app.teacher import TeacherUser, Course

class ScheduleManager:
    """The main controller for all business logic and data handling."""
    def __init__(self, data_path="individual/PST3/data/msms.json"):
        self.data_path = data_path
        self.students = []
        self.teachers = []
        self.courses = []
        self.attendance_log = []
        # ... (next_id counters) ...
        self._load_data()

    def _load_data(self):
        """Loads data from the JSON file and populates the object lists."""
        try:
            with open(self.data_path, 'r') as f:
                data = json.load(f)

                for s in data.get("students", []):
                    student = StudentUser(s["id"], s["name"])
                    student.enrolled_course_ids = s.get("enrolled_course_ids", [])
                    self.students.append(student)

                for t in data.get("teachers", []):
                    teacher = TeacherUser(t["id"], t["name"], t["speciality"])
                    self.teachers.append(teacher)

                for c in data.get("courses", []):
                    course = Course(c["id"], c["name"], c["instrument"], c["teacher_id"])
                    course.enrolled_student_ids = c.get("enrolled_student_ids", [])
                    course.lessons = c.get("lessons", [])
                    self.courses.append(course)

                self.attendance_log = data.get("attendance", [])

        except FileNotFoundError:
            print("Data file not found. Starting with a clean state.")
    
    def _save_data(self):
        """Converts object lists back to dictionaries and saves to JSON."""
        data_to_save = {
            "students": [s.__dict__ for s in self.students],
            "teachers": [t.__dict__ for t in self.teachers],
            "courses": [c.__dict__ for c in self.courses],
            "attendance": self.attendance_log,
            # ... (next_id counters) ...
        }
        with open(self.data_path, 'w') as f:
            json.dump(data_to_save, f, indent=4)

    def check_in(self, student_id, course_id):
        """Records a student's attendance for a course after validation."""
        student = self.find_student_by_id(student_id)
        course = self.find_course_by_id(course_id)
        
        if not student or not course:
            print("Error: Check-in failed. Invalid Student or Course ID.")
            return False
            
        timestamp = datetime.datetime.now().isoformat()
        check_in_record = {"student_id": student_id, "course_id": course_id, "timestamp": timestamp}
        

        self.attendance_log.append(check_in_record)
        self._save_data() 
        print(f"Success: Student {student.name} checked into {course.name}.")
        return True
    
    # TODO: Also implement find_student_by_id and find_course_by_id helper methods.
    def find_student_by_id(self, student_id):
        """Find a StudentUser object using the given ID, or return None if not found"""
        for student in self.students:
            if student.id == student_id:
                return student
        return None
    
    def find_teacher_by_id(self, teacher_id):
        """Find a Teacher object using the given ID, or return None if not found"""
        for teacher in self.teachers:
            if teacher.id == teacher_id:
                return teacher
        return None

    def find_course_by_id(self, course_id):
        """Find a Course object using the given ID, or return None if not found"""
        for course in self.courses:
            if course.id == course_id:
                return course
        return None
    
    def switch_student_course(self, student_id, from_course_id, to_course_id):
        """Switch a student from one course to another if valid."""
        student = self.find_student_by_id(student_id)
        from_course = self.find_course_by_id(from_course_id)
        to_course = self.find_course_by_id(to_course_id)

        if not student or not from_course or not to_course:
            print("Error: Invalid IDs provided.")
            return False

        if from_course_id not in student.enrolled_course_ids:
            print("Error: Student is not enrolled in the original course.")
            return False

        if to_course_id in student.enrolled_course_ids:
            print("Error: Student is already enrolled in the target course.")
            return False

        # Remove from old course
        student.enrolled_course_ids.remove(from_course_id)
        from_course.enrolled_student_ids.remove(student_id)

        # Add to new course
        student.enrolled_course_ids.append(to_course_id)
        to_course.enrolled_student_ids.append(student_id)

        self._save_data()
        print(f"Success: {student.name} was switched from {from_course.name} to {to_course.name}.")
        return True

    def get_lessons_by_day(self, day):
        """Return a list of lessons happening on the given day."""
        lessons_on_day = []
        for course in self.courses:
            for lesson in course.lessons:
                if lesson["day"].lower() == day.lower():
                    lessons_on_day.append({
                        "course_name": course.name,
                        "instrument": course.instrument,
                        "teacher_name": self.find_teacher_by_id(course.teacher_id).name,
                        "start_time": lesson["start_time"],
                        "room": lesson["room"]
                    })
        return lessons_on_day
