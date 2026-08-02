from .student import Student


class Professor:
    def __init__(self, name: str, department: str):
        self.name = name
        self.department = department
        self.__grade_book = {}

    def assign_grade(self, student: Student, subject: str, grade: float) -> None:
        if grade < 0.0 or grade > 4.0:
            raise ValueError("grade must be 0.0-4.0")

        student.add_grade(subject, grade)

        self.__grade_book.setdefault(student.student_id, {})
        self.__grade_book[student.student_id][subject] = grade

    def get_student_record(self, student_id: str) -> dict:
        return dict(self.__grade_book.get(student_id, {}))

    def class_average(self, subject: str) -> float:
        grades = [
            subjects[subject]
            for subjects in self.__grade_book.values()
            if subject in subjects
        ]

        if not grades:
            return 0.0

        return sum(grades) / len(grades)

    def __repr__(self) -> str:
        return f"Professor({self.name!r}, department={self.department!r})"
