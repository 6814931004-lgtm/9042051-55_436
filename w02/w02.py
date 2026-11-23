from Student import Student
from Room import Room
from Building import Building
from Subject import Subject
from Lecturer import Lecturer

s01 = Student ("6814931004","thanpitcha Sukhachit")


r438 = Room("438")
r436 = Room("436")
r434 = Room("434")
r35408 = Room("35408")

b4 = Building("4")
b4.addRoom(r438)
b4.addRoom(r436)
b4.addRoom(r434)
b4.listRooms()

b35 = Building("35")
b35.addRoom(r35408)
b35.listRooms()

subject1 = Subject("9043042-55","Standard in Geoinformatics",1)   
subject2 = Subject("9042051-55","Object-Oriented Programming for Geoinformatics",1)
subject3 = Subject("9043041-59","Spatial Analysis and Modeling",1)
subject4 = Subject("0265011-65","Digital literacy for innovators",1)
subject5 = Subject("9042052-59","Advanced Web Programming",1)
subject6 = Subject("9042041-55","Database Management in Geographic Information Systems",1)

l01 = Lecturer("อ.ภูมิพัฒน์ อุ่นบ้าน")
l02 = Lecturer("อ.นิทัศน์ นิลฉวี")
l03 = Lecturer("อ.วิระ ศรีมาลา")
l04 = Lecturer("อ.ภูวดล บัวบางพลู")


print (s01)
print(b4)
print(b35)
print (r438)
print (r436)
print (r434)
print (r35408)
print(subject1)
print(subject2)
print(subject3)
print(subject4)
print(subject5)
print(subject6)
print(l01)
print(l02)
print(l03)
print(l04)

# ----- ความสัมพันธ์ Room <-> Building -----
print("\n--- Room -> Building ---")
print(f"{r438.roomCode} อยู่ที่อาคาร {r438.building.BuildingCode}")
print(f"{r35408.roomCode} อยู่ที่อาคาร {r35408.building.BuildingCode}")

# สร้างห้องพร้อมระบุอาคารผ่าน constructor
r432 = Room("432", b4)
print(b4)

# ย้ายห้องด้วย setter: ห้อง 434 ย้ายจากอาคาร 4 ไปอาคาร 35
r434.building = b35
print(b4)
b4.listRooms()
print(b35)
b35.listRooms()

# ----- ทดสอบ getter/setter -----
print("\n--- Getter / Setter ---")
s01.fullname = "Thanpitcha Sukhachit"
print(s01.sid, s01.fullname)
subject1.SubjectUnits = 3
print(subject1)
l01.LecturerFullname = "อ.ภูมิพัฒน์ อุ่นบ้าน "
print(l01.LecturerFullname)
b35.BuildingCode = "35A"
print(r35408)
