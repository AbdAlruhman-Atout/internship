import pytest

from course import Course
from professor import Professor
from student import Student


def test_course_is_iterable():
    professor = Professor("Dr. Ali", "CS")
    course = Course("CS-401", "Advanced Python", professor)

    student1 = Student("Omar", 21, "S-001")
    student2 = Student("Nour", 22, "S-002")

    course.enroll(student1)
    course.enroll(student2)

    assert list(course) == [student1, student2]


def test_students_with_same_id_are_equal():
    student1 = Student("Omar", 21, "S-001")
    student2 = Student("Different Name", 30, "S-001")

    assert student1 == student2


def test_students_with_different_ids_are_not_equal():
    student1 = Student("Omar", 21, "S-001")
    student2 = Student("Omar", 21, "S-002")

    assert student1 != student2


def test_student_is_not_equal_to_other_type():
    student = Student("Omar", 21, "S-001")

    assert student != "S-001"


def test_equal_students_have_same_hash():
    student1 = Student("Omar", 21, "S-001")
    student2 = Student("Different Name", 30, "S-001")

    assert hash(student1) == hash(student2)


def test_equal_students_are_deduplicated_in_set():
    student1 = Student("Omar", 21, "S-001")
    student2 = Student("Different Name", 30, "S-001")

    assert len({student1, student2}) == 1


def test_gpa_property_calculates_average():
    student = Student("Omar", 21, "S-001")
    student.add_grade("Python", 3.7)
    student.add_grade("Databases", 3.9)

    assert student.gpa == pytest.approx(3.8)


def test_gpa_property_returns_zero_without_grades():
    student = Student("Omar", 21, "S-001")

    assert student.gpa == 0.0


def test_gpa_is_read_only():
    student = Student("Omar", 21, "S-001")

    with pytest.raises(AttributeError):
        student.gpa = 4.0
