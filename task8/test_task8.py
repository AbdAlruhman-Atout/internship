import pytest

from student import Student
from graduate_student import GraduateStudent
from professor import Professor
from course import Course


def test_graduate_student_gpa_gets_bonus():
    student = GraduateStudent("Layla", 26, "G-007", "ML in Healthcare", 2025)

    student.add_grade("Research Methods", 3.8)
    student.add_grade("Advanced ML", 3.9)

    assert student.gpa() == pytest.approx(3.95)

def test_graduate_student_thesis_summary():
    student = GraduateStudent(
        "Layla",
        26,
        "G-007",
        "ML in Healthcare",
        2025,
        "Dr. Hassan",
    )

    assert (
        student.thesis_summary()
        == "'ML in Healthcare' — supervised by Dr. Hassan, defence 2025"
    )


def test_professor_assign_grade_updates_student():
    prof = Professor("Dr. Ali", "Computer Science")
    student = Student("Omar", 21, "S-001")

    prof.assign_grade(student, "Python", 3.7)

    assert student.gpa() == 3.7
    assert prof.get_student_record("S-001") == {"Python": 3.7}


def test_professor_rejects_invalid_grade():
    prof = Professor("Dr. Ali", "Computer Science")
    student = Student("Omar", 21, "S-001")

    with pytest.raises(ValueError):
        prof.assign_grade(student, "Python", 5.0)


def test_professor_class_average():
    prof = Professor("Dr. Ali", "Computer Science")
    s1 = Student("Omar", 21, "S-001")
    s2 = Student("Nour", 22, "S-002")

    prof.assign_grade(s1, "Python", 3.7)
    prof.assign_grade(s2, "Python", 3.3)

    assert prof.class_average("Python") == 3.5


def test_course_enroll_and_len():
    prof = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", prof)
    student = Student("Omar", 21, "S-001")

    assert course.enroll(student) is True
    assert len(course) == 1
    assert student in course


def test_course_duplicate_enrollment_raises_error():
    prof = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", prof)
    student = Student("Omar", 21, "S-001")

    course.enroll(student)

    with pytest.raises(ValueError):
        course.enroll(student)


def test_course_roster_is_sorted():
    prof = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", prof)

    course.enroll(Student("Omar", 21, "S-001"))
    course.enroll(Student("Nour", 22, "S-002"))
    course.enroll(Student("Layla", 26, "G-007"))

    assert course.roster() == ["Layla", "Nour", "Omar"]


def test_course_top_student():
    prof = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", prof)

    s1 = Student("Omar", 21, "S-001")
    s2 = Student("Nour", 22, "S-002")

    course.enroll(s1)
    course.enroll(s2)

    prof.assign_grade(s1, "CS-401", 3.5)
    prof.assign_grade(s2, "CS-401", 3.9)

    assert course.top_student() == s2


def test_course_drop_student():
    prof = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", prof)
    student = Student("Omar", 21, "S-001")

    course.enroll(student)

    assert course.drop("S-001") is True
    assert len(course) == 0
    assert student not in course


def test_course_summary():
    prof = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", prof)

    assert course.summary() == (
        "CS-401 | Advanced Python | Prof: Dr. Ali | Enrolled: 0"
    )