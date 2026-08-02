from course import Course
from professor import Professor
from student import Student


professor = Professor("Dr. Ali", "Computer Science")
course = Course("CS-401", "Advanced Python", professor)

student1 = Student("Omar", 21, "S-001")
student2 = Student("Nour", 22, "S-002")
same_as_student1 = Student("Different Name", 30, "S-001")

student1.add_grade("Python", 3.7)
student1.add_grade("Databases", 3.9)

student2.add_grade("Python", 3.4)

course.enroll(student1)
course.enroll(student2)

print("Course iteration:")

for student in course:
    print(student)

print("\nCourse converted to list:")
print(list(course))

print("\nID-based equality:")
print(student1 == same_as_student1)

print("\nStudents in a set:")
print({student1, same_as_student1, student2})

print("\nComputed GPA:")
print(student1.gpa)
print(student2.gpa)
