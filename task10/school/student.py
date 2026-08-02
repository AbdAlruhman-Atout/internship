class Student:
    def __init__(self, name: str, age: int, student_id: str):
        self.name = name
        self.age = age
        self.student_id = student_id
        self._grades: dict[str, float] = {}

    def add_grade(self, subject: str, grade: float) -> None:
        self._grades[subject] = grade

    @property
    def gpa(self) -> float:
        if not self._grades:
            return 0.0

        return sum(self._grades.values()) / len(self._grades)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented

        return self.student_id == other.student_id

    def __hash__(self) -> int:
        return hash(self.student_id)

    def __repr__(self) -> str:
        return f"Student({self.name!r}, id={self.student_id!r})"
