import json
import datetime
from app.student import StudentUser
from app.teacher import TeacherUser, Course

class ScheduleManager:
    """The main controller for all business logic and data handling."""
    def __init__(self, data_path="data/msms.json"):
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
                
                self.students = data.get("students", [])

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
    
    def find_course_by_id(self, course_id):
        """Find a Course object using the given ID, or return None if not found"""
        for course in self.courses:
            if course.id == course_id:
                return course
        return None