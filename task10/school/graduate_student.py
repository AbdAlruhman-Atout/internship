from .student import Student


class GraduateStudent(Student):
    def __init__(
        self,
        name: str,
        age: int,
        student_id: str,
        thesis_title: str,
        defence_year: int,
        supervisor: str = "TBD",
    ):
        super().__init__(name, age, student_id)
        self.thesis_title = thesis_title
        self.defence_year = defence_year
        self.supervisor = supervisor

    @property
    def gpa(self) -> float:
        base_gpa = super().gpa

        if base_gpa > 3.5:
            return base_gpa + 0.1

        return base_gpa

    def thesis_summary(self) -> str:
        return (
            f"{self.thesis_title!r} — supervised by "
            f"{self.supervisor}, defence {self.defence_year}"
        )

    def __repr__(self) -> str:
        return f"GraduateStudent({self.name!r}, " f"thesis={self.thesis_title!r})"
