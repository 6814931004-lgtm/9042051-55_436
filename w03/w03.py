from Faculty import Faculty
from Program import Program
from Student import Student
from Lecturer import Lecturer
from Subject import Subject
from Building import Building
from Room import Room
from Course import Course
from Enrollment import Enrollment

# ----- Faculty / Program / Student -----
fac = Faculty("Faculty of Science and Technology")
prog = Program("Geoinformatics", fac)
s01 = Student("6814931004", "Thanpitcha Sukhachit", prog)

# ----- Building / Room -----
b4 = Building("4")
b35 = Building("35")
r438 = Room("438", b4)
r436 = Room("436", b4)
r434 = Room("434", b4)
r35408 = Room("35408", b35)

# ----- Subject -----
subject1 = Subject("9043042-55", "Standard in Geoinformatics", 3)
subject2 = Subject("9042051-55", "Object-Oriented Programming for Geoinformatics", 3)
subject3 = Subject("9043041-59", "Spatial Analysis and Modeling", 3)
subject4 = Subject("0265011-65", "Digital literacy for innovators", 3)
subject5 = Subject("9042052-59", "Advanced Web Programming", 3)
subject6 = Subject("9042041-55", "Database Management in Geographic Information Systems", 3)

# ----- Lecturer -----
l01 = Lecturer("อ.ภูมิพัฒน์ อุ่นบ้าน")
l02 = Lecturer("อ.นิทัศน์ นิลฉวี")
l03 = Lecturer("อ.วิระ ศรีมาลา")
l04 = Lecturer("อ.ภูวดล บัวบางพลู")

# ----- Course = Subject + section + Lecturer + Room -----
c1 = Course(1, subject1, l01, r438)
c2 = Course(1, subject2, l02, r436)
c3 = Course(1, subject3, l03, r434)
c4 = Course(1, subject4, l04, r35408)
c5 = Course(1, subject5, l02, r436)
c6 = Course(1, subject6, l01, r438)

# ----- Enrollment -----
e01 = Enrollment(s01, 2, 2568)
for c in (c1, c2, c3, c4, c5, c6):
    e01.addCourse(c)

print(e01)
e01.showEnrollment()

# ----- ทดสอบถอนวิชา / ดูความสัมพันธ์ -----
print("\n--- ถอนรายวิชา", subject4.subCode, "---")
e01.removeCourse(c4)
print(e01)

print("\n--- ความสัมพันธ์ ---")
print(f"{s01.fullname} -> {s01.program} -> {s01.program.faculty}")
print(f"{c1.subject.subCode} สอนโดย {c1.lecturer.fullname} ที่ {c1.room}")
