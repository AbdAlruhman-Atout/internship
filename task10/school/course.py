from .professor import Professor
from .student import Student


class Course:
    def __init__(
        self,
        code: str,
        title: str,
        professor: Professor,
        max_capacity: int = 30,
    ):
        self.code = code
        self.title = title
        self.professor = professor
        self._students: list[Student] = []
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

    def top_student(self) -> Student | None:
        return max(
            self._students,
            key=lambda student: student.gpa,
            default=None,
        )

    def summary(self) -> str:
        return (
            f"{self.code} | {self.title} | "
            f"Prof: {self.professor.name} | Enrolled: {len(self)}"
        )

    def __len__(self) -> int:
        return len(self._students)

    def __contains__(self, student: Student) -> bool:
        return any(
            enrolled.student_id == student.student_id for enrolled in self._students
        )

    def __iter__(self):
        return iter(self._students)
