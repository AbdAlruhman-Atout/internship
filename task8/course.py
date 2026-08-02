from professor import Professor
from student import Student
from graduate_student import GraduateStudent


class Course:
    def __init__(
        self, code: str, title: str, professor: Professor, max_capacity: int = 30
    ):
        self.code = code
        self.title = title
        self.professor = professor
        self._students = []
        self._max_capacity = max_capacity

    def enroll(self, student: Student) -> bool:
        if student in self:
            raise ValueError("student already enrolled")

        if len(self._students) >= self._max_capacity:
            return False

        self._students.append(student)
        return True

    def drop(self, student_id: str) -> bool:
        for student in self._students:
            if student.student_id == student_id:
                self._students.remove(student)
                return True

        return False

    def roster(self) -> list[str]:
        return sorted(student.name for student in self._students)

    def top_student(self):
        return max(self._students, key=lambda student: student.gpa(), default=None)

    def summary(self) -> str:
        return (
            f"{self.code} | {self.title} | "
            f"Prof: {self.professor.name} | Enrolled: {len(self)}"
        )

    def __len__(self):
        return len(self._students)

    def __contains__(self, student):
        return any(s.student_id == student.student_id for s in self._students)


prof = Professor("Dr. Ali", "CS")
course = Course("CS-401", "Advanced Python", prof)

s1 = Student("Omar", 21, "S-001")
s2 = Student("Nour", 22, "S-002")
s3 = GraduateStudent("Layla", 26, "G-007", "ML in Healthcare", 2025)

course.enroll(s1)
course.enroll(s2)
course.enroll(s3)

prof.assign_grade(s1, "CS-401", 3.5)
prof.assign_grade(s2, "CS-401", 3.9)
prof.assign_grade(s3, "CS-401", 3.7)

print(len(course))
print(s1 in course)
print(course.roster())
print(course.top_student())
print(course.summary())

course.drop("S-001")
print(len(course))  # 2
